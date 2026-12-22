import streamlit as st

from app import ui

info = ui.content("info")
st.title("Before You Arrive", anchor=False)
st.write("Know where to go, what to bring and what to have ready. Tick things off as you go.")

st.subheader("Where to be", anchor=False)
ui.venues()

for col, group in zip(st.columns(3, gap="large"), info["checklist"]):
    with col:
        st.subheader(group["title"], anchor=False)
        for item in group["items"]:
            st.checkbox(item, key=f"prep-{item}", wrap=True, persist_state="session")
st.info(info["travel_note"], icon=":material/flight:")
