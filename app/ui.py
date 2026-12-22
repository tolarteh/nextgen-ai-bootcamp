"""Shared building blocks for every page."""
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent.parent
PROGRAMME = "NextGen AI Masterclass"
DATES = "23 to 24 January 2027"


def load_style() -> None:
    st.html(f"<style>{(ROOT / 'app' / 'style.css').read_text()}</style>")


def eyebrow(text: str) -> None:
    st.html(f'<div class="eyebrow">{text}</div>')


def footer() -> None:
    st.image(str(ROOT / "assets" / "crimson_logo_crimson.png"), width=140)
    st.html(f'<div class="footer">{PROGRAMME} | Hong Kong, {DATES}</div>')
