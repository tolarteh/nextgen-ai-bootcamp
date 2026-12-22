from datetime import date

import streamlit as st

from app import ui

info = ui.content("info")
days_left = (date(2027, 1, 23) - ui.now_hkt().date()).days

with st.container(key="hero"):
    text, logo = st.columns([3, 2], vertical_alignment="center")
    with text:
        ui.eyebrow("Prudential x Standard Chartered x Crimson Education")
        st.title("Build with AI in two days.", anchor=False)
        st.html(f'<p class="meta">{ui.DATES} | Hong Kong | In person</p>')
        if days_left > 0:
            st.html(f'<p class="countdown">{days_left} days to go</p>')
    logo.image(str(ui.ROOT / "assets" / "crimson_logo_white.png"), width=200)

st.write("")
pages = [
    ("app/views/schedule.py", "Schedule", "Both days, hour by hour, with what's on now."),
    ("app/views/challenges.py", "Challenges", "Ten real-world problems. Your team picks one."),
    ("app/views/materials.py", "Materials", "Slides, notebooks and checklists for each session."),
    ("app/views/qna.py", "Q&A", "Stuck? Ask the mentors and see their answers."),
]
for col, (path, title, blurb) in zip(st.columns(4), pages):
    with col.container(border=True, key=f"card-go-{title}", height="stretch"):
        st.page_link(path, label=f"**{title}**", icon=":material/arrow_forward:")
        ui.note(blurb)

st.subheader("Where to be", anchor=False)
for col, day in zip(st.columns(2), ui.content("schedule")["day"]):
    with col:
        ui.venue(day)

prep, awards = st.columns(2, gap="large")
with prep:
    st.subheader("Before you arrive", anchor=False)
    for item in info["before_you_arrive"]:
        st.checkbox(item, key=f"prep-{item}", wrap=True, persist_state="session")
with awards:
    st.subheader("Awards", anchor=False)
    for award in info["award"]:
        st.markdown(f"**{award['group']}:** " + " · ".join(award["names"]))
