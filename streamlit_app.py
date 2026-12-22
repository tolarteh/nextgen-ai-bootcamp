import streamlit as st

from app import ui

st.set_page_config(page_title="NextGen AI Masterclass", page_icon=":material/school:", layout="wide")
ui.load_style()

pages = [
    st.Page("app/views/home.py", title="Start here", icon=":material/home:", default=True),
    st.Page("app/views/schedule.py", title="Schedule", icon=":material/calendar_month:"),
    st.Page("app/views/challenges.py", title="Challenges", icon=":material/lightbulb:"),
    st.Page("app/views/materials.py", title="Materials", icon=":material/menu_book:"),
    st.Page("app/views/qna.py", title="Q&A", icon=":material/forum:"),
]
st.navigation(pages, position="top").run()
ui.footer()
