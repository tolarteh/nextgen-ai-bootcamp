import streamlit as st

from app import ui

pages = [
    st.Page("app/views/home.py", title="Start here", default=True),
    st.Page("app/views/before_you_arrive.py", title="Before You Arrive"),
    st.Page("app/views/day_1.py", title="Day 1"),
    st.Page("app/views/day_2.py", title="Day 2"),
    st.Page("app/views/challenges.py", title="Challenges"),
    st.Page("app/views/qna.py", title="Q&A"),
]
page = st.navigation(pages, position="hidden")
st.set_page_config(page_title=f"{page.title} | {ui.PROGRAMME}", page_icon=":material/school:", layout="wide")
ui.load_style()
ui.top_nav(pages, page)
page.run()
ui.footer()
