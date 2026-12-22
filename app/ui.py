"""Shared building blocks for every page."""
import tomllib
from datetime import datetime, timedelta, timezone
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent.parent
PROGRAMME = "NextGen AI Masterclass"
DATES = "23 to 24 January 2027"
HKT = timezone(timedelta(hours=8))


def load_style() -> None:
    st.html(f"<style>{(ROOT / 'app' / 'style.css').read_text()}</style>")


def top_nav(pages: list, current) -> None:
    """Tabs built from page links, so every page stays visible on phones too."""
    with st.container(horizontal=True, vertical_alignment="center", gap="xsmall", key="nav"):
        st.html(f'<div class="brand">{PROGRAMME}</div>', width="content")
        for page in pages:
            with st.container(width="content", key="nav-current" if page == current else None):
                st.page_link(page)
    st.space("small")


def eyebrow(text: str) -> None:
    st.html(f'<div class="eyebrow">{text}</div>')


def note(text: str) -> None:
    """Secondary text. st.caption fades to 60% opacity, below the 4.5:1 contrast minimum."""
    st.markdown(f":small[:gray[{text}]]")


def tbc(text: str = "TBC") -> str:
    """Inline marker for details not confirmed yet."""
    return f'<span class="tbc">{text}</span>'


def footer() -> None:
    with st.container(key="footer"):
        st.image(str(ROOT / "assets" / "crimson_logo_crimson.png"), width=140)
        st.html(f'<div class="footer">{PROGRAMME} | Hong Kong, {DATES}</div>')


@st.cache_data
def content(name: str) -> dict:
    """Read a TOML file from content/ (all event copy lives there, not in code)."""
    return tomllib.loads((ROOT / "content" / f"{name}.toml").read_text())


def now_hkt() -> datetime:
    return datetime.now(HKT)
