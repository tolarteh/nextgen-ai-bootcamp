import streamlit as st

from app import ui

home = st.Page("app/views/home.py", title="Home", default=True)
prepare = st.Page("app/views/before_you_arrive.py", title="Before You Arrive")
day_1 = st.Page("app/views/day_1.py", title="Day 1")
day_2 = st.Page("app/views/day_2.py", title="Day 2")
resources = st.Page("app/views/resources_help.py", title="Resources & Help")
menu = [home, prepare, day_1, day_2, resources]

# Pages opened from a card, with the menu tab that stays lit while they are open.
inside = {
    st.Page("app/views/challenges.py", title="AI Innovation Challenge"): day_2,
    st.Page("app/views/qna.py", title="Ask a mentor"): resources,
}

page = st.navigation([*menu, *inside], position="hidden")
st.set_page_config(page_title=f"{page.title} | {ui.PROGRAMME}", page_icon=":material/school:", layout="wide")
ui.load_style()
ui.top_nav(menu, inside.get(page, page))
page.run()
ui.footer()
