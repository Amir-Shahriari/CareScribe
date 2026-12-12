"""De-identification must stay linear in the size of the document.

The wrapped-text pass flattens a document to a single line, and
`_is_labelled_date_field` used to slice "the line before the date" -- which was
the whole document up to it -- and regex-scan it, once per date. A 36 KB file of
dated lines took 1.75 s, and this runs on whatever a clinician uploads. Bounding
the scan brought that to under 0.1 s with byte-identical output on every corpus
document, with and without the NER model.

Wall-clock thresholds are flaky across machines, so these compare the scan
against itself: a linear algorithm roughly doubles when the input doubles; a
quadratic one roughly quadruples.
"""

from __future__ import annotations

import time
from unittest import mock

from carescribe.core import deidentify


def _rules_only_seconds(lines: int) -> float:
    text = "DOB: 26 July 1996\n" * lines
    with mock.patch.object(deidentify, "get_analyzer", return_value=None):
        best = float("inf")
        for _ in range(3):  # best of three, to shed one-off scheduler noise
            started = time.perf_counter()
            deidentify.deidentify(text)
            best = min(best, time.perf_counter() - started)
    return best


def test_many_dated_lines_scale_linearly_not_quadratically():
    small = _rules_only_seconds(400)
    large = _rules_only_seconds(1600)  # 4x the input
    ratio = large / small
    # Linear predicts ~4; quadratic ~16. 9 separates them with room for noise.
    assert ratio < 9, f"4x the input took {ratio:.1f}x as long (quadratic is ~16x)"


def test_the_prefix_scan_is_bounded():
    """A date deep in a flattened document must not read everything before it."""
    reads: list[int] = []
    real = deidentify._DATE_FIELD_LABEL

    class Spy:
        def match(self, s, *a, **k):
            reads.append(len(s))
            return real.match(s, *a, **k)

    text = ("x " * 20_000) + "DOB: 26 July 1996"
    with mock.patch.object(deidentify, "_DATE_FIELD_LABEL", Spy()):
        deidentify._is_labelled_date_field(text, len(text) - len("26 July 1996"))
    assert all(n <= deidentify._LABEL_PREFIX_MAX for n in reads), max(reads, default=0)


def test_a_real_labelled_date_is_still_recognised():
    """The bound must not cost the thing the function exists to find."""
    cases = [
        ("Admission date: 11 May 2026", "11 May 2026"),
        ("DOB: 26 July 1996", "26 July 1996"),
        # Both ends of a labelled range must anchor, not just the first.
        ("Certificate period: 05/03/2026 to 02/04/2026", "05/03/2026"),
        ("Certificate period: 05/03/2026 to 02/04/2026", "02/04/2026"),
    ]
    preamble = "Preamble paragraph.\n" * 50
    for line, date in cases:
        text = preamble + line
        start = len(preamble) + line.index(date)
        assert deidentify._is_labelled_date_field(text, start), (line, date)


def test_prose_before_a_date_is_not_a_label():
    """The bound also must not invent a label where there is none."""
    line = "The patient said that on 11 May 2026 she felt better."
    text = "Preamble.\n" * 10 + line
    start = text.index("11 May 2026")
    assert not deidentify._is_labelled_date_field(text, start)
