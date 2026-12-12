"""A specimen page for the CareScribe theme: every widget the stylesheet targets.

Streamlit exposes no public API for its DOM, so `carescribe/ui/theme.py` styles
it by `data-testid`, and those ids change between releases without notice. The
1.41 -> 1.64 upgrade removed `stVerticalBlockBorderWrapper`, which the card rule
walked through, and replaced BaseWeb tabs, which the tab rules targeted. The
test suite stayed green, because nothing in it renders CSS.

Run this after any Streamlit upgrade and look at it:

    streamlit run packaging/theme_specimen.py

`packaging/check_theme_dom.py` does the same headlessly and reports which of the
stylesheet's selectors match nothing in the live DOM.

No patient data, no store, no sign-in: widgets only.
"""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from carescribe.ui import components as ui  # noqa: E402
from carescribe.ui import theme  # noqa: E402

st.set_page_config(page_title="CareScribe theme specimen", layout="wide")
theme.inject()

st.markdown(ui.hero("CareScribe", "Theme specimen", "offline"), unsafe_allow_html=True)
st.markdown(ui.step_tracker(2), unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## Sidebar heading")
    st.subheader("Session")
    # The real keys: the theme styles these two buttons by `.st-key-<key>`.
    st.button("Clear session - wipe PHI", type="primary", key="wipe_phi_btn")
    st.button("Model card", key="open_model_card")
    st.divider()
    st.caption("A caption in the sidebar.")

with st.container(border=True):
    st.markdown('<span class="cs-card"></span>', unsafe_allow_html=True)
    st.markdown("### A step card")
    st.markdown("#### Section label")
    st.write("Body text inside a bordered card.")
    left, right = st.columns(2)
    left.button("Primary action", type="primary", key="p")
    right.button("Secondary action", key="s")

tab_a, tab_b = st.tabs(["Upload files", "Point at a local folder"])
with tab_a:
    st.file_uploader("Documents", accept_multiple_files=True, key="up")
with tab_b:
    st.text_input("Folder", key="folder")

st.markdown("## An h2 heading")
st.header("st.header")
st.markdown("##### An h5 label")
st.divider()
st.text("st.text output")
st.table({"#": [1], "Document": ["a.txt"], "Status": ["approved"]})
st.selectbox("Patient", ["No patient (scratch)", "Test Patient"], key="sel")

st.info("Info alert.")
st.success("Success alert.")
st.warning("Warning alert.")
st.error("Error alert.")

with st.expander("An expander"):
    st.code("residual_scan(text)", language="python")

st.checkbox("I have read the redacted preview", key="attest")
st.radio("Document under review", ["a.txt", "b.txt"], key="doc", horizontal=True)
st.number_input("Temperature", value=0.0, key="temp")
st.text_area("Plain text", "Patient: [PATIENT]", key="ta", disabled=True)
st.progress(0.4)
st.dataframe({"value": ["[PATIENT]"], "type": ["PATIENT_NAME"]})

with st.form("f"):
    st.text_input("Username", key="u")
    st.form_submit_button("Sign in")
