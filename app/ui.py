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


def tbc(text: str) -> None:
    """Marker for details not confirmed yet; an empty text shows nothing."""
    if text:
        st.html(f'<span class="tbc">{text}</span>')


def cards(links: list[tuple[str, str, str]]) -> None:
    """Row of cards that open a page: (page path, title, one line about it)."""
    for col, (path, title, blurb) in zip(st.columns(len(links)), links):
        with col.container(border=True, key=f"card-go-{title}", height="stretch"):
            st.page_link(path, label=f"**{title}**", icon=":material/arrow_forward:")
            note(blurb)


def venue(day: dict) -> None:
    """Card with where and when one day happens."""
    with st.container(border=True, key=f"card-venue-{day['name']}", height="stretch"):
        eyebrow(f"{day['name']} | {day['label']}")
        st.subheader(day["venue"], anchor=False)
        st.markdown(f"{day['address']}\n\n**{day['hours']}**")
        if not day["venue_confirmed"]:
            tbc("Venue and hours to be confirmed")


def venues() -> None:
    """Both venue cards side by side."""
    for col, day in zip(st.columns(2), content("schedule")["day"]):
        with col:
            venue(day)


def footer() -> None:
    with st.container(key="footer"):
        st.image(str(ROOT / "assets" / "crimson_logo_crimson.png"), width=140)
        st.html(f'<div class="footer">{PROGRAMME} | Hong Kong, {DATES}</div>')


def content(name: str) -> dict:
    """Read a TOML file from content/ (all event copy lives there, not in code)."""
    return tomllib.loads((ROOT / "content" / f"{name}.toml").read_text())


def now_hkt() -> datetime:
    return datetime.now(HKT)
