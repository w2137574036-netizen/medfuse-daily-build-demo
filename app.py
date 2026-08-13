"""MedFuse Daily Build — interaction-only fundraising concept demo."""

from __future__ import annotations

import json
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


THEMES = {"mugwort", "sachet", "dragon", "sound", "hearing", "student_art"}
HTML_PATH = Path(__file__).with_name("medfuse_demo.html")

st.set_page_config(
    page_title="MedFuse Daily Build — Interactive Concept Demo",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# The interactive prototype lives in one sandboxed HTML component. Streamlit only
# supplies the page and share-link theme; all simulated data stays in the browser.
st.markdown(
    """
    <style>
      html, body, [data-testid="stAppViewContainer"], .stApp,
      [data-testid="stMain"], [data-testid="stMainBlockContainer"] {
        height: 100vh !important; min-height: 100vh !important; overflow: hidden !important;
      }
      [data-testid="stMainBlockContainer"] {
        max-width: none !important; padding: 0 !important; margin: 0 !important;
      }
      [data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stSidebar"],
      [data-testid="stDecoration"], [data-testid="stStatusWidget"], footer { display: none !important; }
      .stElementContainer, .stHtml, iframe {
        width: 100% !important; height: 100vh !important; min-height: 100vh !important;
        border: 0 !important; display: block !important;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

requested_theme = st.query_params.get("theme", "mugwort")
initial_theme = requested_theme if requested_theme in THEMES else "mugwort"
html = HTML_PATH.read_text(encoding="utf-8").replace(
    "__INITIAL_THEME__", json.dumps(initial_theme)
)

components.html(html, height=1000, scrolling=False, tab_index=0)
