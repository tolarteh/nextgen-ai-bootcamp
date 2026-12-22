import streamlit as st

from app import ui

ui.eyebrow("Materials")
st.title("Everything for each session", anchor=False)
st.write("Links open as each session is published. Tick the checklist to track your team's progress.")

modules = ui.content("materials")["module"]
for tab, m in zip(st.tabs([m["name"] for m in modules]), modules):
    with tab:
        ui.eyebrow(m["when"])
        st.subheader(m["title"], anchor=False)
        st.write(m["summary"])
        links, checklist = st.columns(2, gap="large")
        links.markdown("**Resources**")
        checklist.markdown("**Before you leave the session**")
        for r in m["resources"]:
            label = r["label"] if r["url"] else f"{r['label']} (coming soon)"
            links.link_button(label, r["url"] or "#", disabled=not r["url"], width="stretch")
        done = [
            checklist.checkbox(item, key=f"{m['name']}-{item}", wrap=True, persist_state="session")
            for item in m["exit"]
        ]
        checklist.progress(sum(done) / len(done), text=f"{sum(done)} of {len(done)} done")
