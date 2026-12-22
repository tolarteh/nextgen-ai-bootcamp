from datetime import date

import streamlit as st

from app import ui

info = ui.content("info")
days_left = (date(2027, 1, 23) - ui.now_hkt().date()).days

with st.container(key="hero"):
    text, logo = st.columns([3, 2], vertical_alignment="center")
    with text:
        ui.eyebrow("Prudential x Standard Chartered x Crimson Education")
        st.title(f"Welcome to {ui.PROGRAMME}!", anchor=False)
        st.html('<p class="tagline">Your launchpad from campus to career.</p>')
        st.html(f'<p class="meta">{ui.DATES} | Hong Kong | In person</p>')
        if days_left > 0:
            st.html(f'<p class="countdown">{days_left} days to go</p>')
    logo.image(str(ui.ROOT / "assets" / "crimson_logo_white.png"), width=200)

st.write("")
ui.cards([
    ("app/views/before_you_arrive.py", "Get Ready", "Everything you need before arriving."),
    ("app/views/day_1.py", "Explore Day 1", "Schedule, sessions and learning resources."),
    ("app/views/day_2.py", "Explore Day 2", "Group challenge, presentations and resources."),
])
st.write(info["welcome"])

st.subheader("Where to be", anchor=False)
ui.venues()

st.subheader("What you will take away", anchor=False)
for col, outcome in zip(st.columns(3), info["outcome"]):
    with col.container(border=True, key=f"card-{outcome['title']}", height="stretch"):
        st.markdown(f"**{outcome['title']}**\n\n{outcome['text']}")
