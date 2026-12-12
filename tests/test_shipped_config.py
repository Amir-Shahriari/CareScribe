"""The configuration that ships to clinicians, and the theme's Streamlit coupling.

Two things that fail silently, so they are pinned here:

* `.streamlit/config.toml` travels inside the desktop build. `runOnSave = true`
  shipped once -- a development setting that left a file watcher running on
  every clinician's machine.
* `carescribe/ui/theme.py` styles Streamlit's private DOM by `data-testid`. The
  1.41 -> 1.64 upgrade removed several of the ids it used; every step card and
  the tabs lost their design and the suite stayed green, because nothing here
  renders CSS. The full check needs a browser (`packaging/check_theme_dom.py`);
  this is the cheap guard that the known-dead ids do not come back.
"""

from __future__ import annotations

import tomllib
from pathlib import Path

from carescribe.ui import theme

ROOT = Path(__file__).resolve().parent.parent
CONFIG = tomllib.loads((ROOT / ".streamlit" / "config.toml").read_text(encoding="utf-8"))


def test_the_server_is_loopback_only():
    assert CONFIG["server"]["address"] == "127.0.0.1"


def test_no_usage_statistics():
    assert CONFIG["browser"]["gatherUsageStats"] is False


def test_no_development_file_watching_ships():
    assert CONFIG["server"]["runOnSave"] is False
    assert CONFIG["server"]["fileWatcherType"] == "none"


def test_exception_detail_is_not_printed_into_the_page():
    """An exception message can quote the document it failed on."""
    assert CONFIG["client"]["showErrorDetails"] == "none"


def test_the_developer_menu_is_hidden():
    assert CONFIG["client"]["toolbarMode"] in {"viewer", "minimal"}


# Selectors that matched nothing after the Streamlit 1.64 upgrade. If one comes
# back, it is styling an element that no longer exists.
DEAD_IN_1_64 = (
    'data-testid="stVerticalBlockBorderWrapper"',
    'data-testid="stHeadingContainer"',
    'data-testid="stCodeBlock"',
    'data-testid="stDecoration"',
    'data-baseweb="tab-list"',
    'data-baseweb="tab"',
    'data-baseweb="tab-highlight"',
    'data-baseweb="tab-border"',
    'data-baseweb="select"',
)


def test_the_theme_does_not_target_ids_streamlit_removed():
    found = [sel for sel in DEAD_IN_1_64 if sel in theme.CSS]
    assert not found, (
        f"theme.py targets {found}, which Streamlit 1.64 no longer renders. "
        f"Run packaging/check_theme_dom.py against the live DOM."
    )


def test_the_card_and_tab_rules_target_the_current_structure():
    assert '[data-testid="stTabs"] [role="tablist"]' in theme.CSS
    assert '[data-testid="stTab"][aria-selected="true"]' in theme.CSS
    assert ".react-aria-SelectionIndicator" in theme.CSS
    assert '[data-testid="stVerticalBlock"]:has(' in theme.CSS
