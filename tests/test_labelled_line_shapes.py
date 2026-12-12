"""Labelled names in the shapes real records use that the rules used to miss.

Each of these rode out whole with no NER model loaded -- found by a hostile
review, not by the corpora, none of which contain the shapes. Closing them
changed the output of zero of the 35 corpus documents, with or without NER, so
the widening added no redaction anywhere the corpora look.

Rules-only throughout: that is the supported state of a machine with no spaCy
model, and the only state in which a hole in the regex layer is visible.
"""

from __future__ import annotations

from unittest import mock

import pytest

from carescribe.core import deidentify


def rules_only(text: str) -> str:
    with mock.patch.object(deidentify, "get_analyzer", return_value=None):
        return deidentify.deidentify(text).redacted_text


MUST_REDACT = [
    # A list marker hid the label from the start-of-line anchor.
    ("- Patient: Jonathan Blake", "Jonathan Blake"),
    ("* Patient: Jonathan Blake", "Jonathan Blake"),
    ("1. Patient: Jonathan Blake", "Jonathan Blake"),
    ("2) Client: Jonathan Blake", "Jonathan Blake"),
    ("• Next of kin: Priya Whitfield", "Priya Whitfield"),
    ("- Re: Jonathan Blake", "Jonathan Blake"),
    # Delimited exports. The DOB and NHS number beside the name were redacted.
    ("Patient: Jonathan Blake; DOB: 26/07/1996; NHS: 186 085 6845", "Jonathan Blake"),
    ("Patient: Jonathan Blake/ward 4", "Jonathan Blake"),
    ("Patient: Jonathan Blake]", "Jonathan Blake"),
    ("NOK: Priya Whitfield; wife", "Priya Whitfield"),
    # A non-ASCII initial stopped the match at the first accented capital.
    ("Patient: Björn Åström", "Åström"),
    ("Patient: Łukasz Nowak", "Łukasz"),
    ("Patient: Élodie Durand", "Élodie"),
    ("Patient: Zoë Öztürk", "Öztürk"),
    # A bracketed title before the name.
    ("Patient: (Mrs) Jonathan Blake", "Jonathan Blake"),
    ("Next of kin: (Mr) David Chen", "David Chen"),
]


@pytest.mark.parametrize("line,value", MUST_REDACT, ids=lambda v: str(v)[:36])
def test_the_name_is_redacted(line, value):
    assert value not in rules_only(line)


MUST_PRESERVE = [
    # A list marker must not turn a clinical line into an identity field.
    ("- Plan: Increase Sertraline to 100mg", "Increase Sertraline"),
    ("1. Diagnosis: Chronic Obstructive Pulmonary Disease", "Chronic Obstructive"),
    ("- 3 tablets daily; review in 2/52", "3 tablets daily"),
    # The placeholder vocabulary still holds behind a marker or a new terminator.
    ("- Patient: Unknown  Status: Discharged", "Unknown"),
    ("1) Next of kin: Deceased", "Deceased"),
    ("Patient: Not Provided; DOB: 26/07/1996", "Not Provided"),
    ("Carer: Self; Phone: none", "Self"),
    # And the scoped `Re:` still refuses lowercase subjects.
    ("- Re: medication review", "medication review"),
]


@pytest.mark.parametrize("line,value", MUST_PRESERVE, ids=lambda v: str(v)[:36])
def test_clinical_text_survives(line, value):
    assert value in rules_only(line)


def test_the_marker_and_title_are_kept_as_written():
    """Only the name is replaced -- the structure of the line is not."""
    assert rules_only("- Patient: (Mrs) Jonathan Blake") == "- Patient: (Mrs) [PATIENT]"


def test_a_heading_is_read_from_the_lines_above_not_the_whole_text():
    """`_under_relative_heading` split the entire text before every span."""
    text = ("Filler line.\n" * 2000) + "NEXT OF KIN\nPriya Whitfield\n"
    start = text.index("Priya")
    assert deidentify._under_relative_heading(text, start)
    far = ("Filler line.\n" * 5) + "NEXT OF KIN\n" + ("Filler line.\n" * 10) + "Priya\n"
    assert not deidentify._under_relative_heading(far, far.index("Priya"))
