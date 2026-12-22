import streamlit as st

from app import ui

pitch = ui.content("pitch")
st.title("AI Innovation Challenge", anchor=False)
st.write("Pick a real business problem, build an AI prototype with your team and pitch it to the judges on Day 2.")
brief, judging, toolkit = st.tabs(["The 10 problems", "Judging", "Pitch toolkit"])

with brief:
    st.write("Your team chooses one problem in Module 1. Each card shows what you are expected to deliver.")
    st.page_link("app/views/resources_help.py", label="See the AI tools you can use", icon=":material/arrow_forward:")
    challenges = ui.content("challenges")["challenge"]
    pathways = sorted({c["pathway"] for c in challenges})
    picked = st.pills("Filter by pathway", pathways, selection_mode="multi") or pathways

    shown = [(n, c) for n, c in enumerate(challenges, 1) if c["pathway"] in picked]
    for row in range(0, len(shown), 2):
        for col, (n, c) in zip(st.columns(2), shown[row:row + 2]):
            with col.container(border=True, key=f"card-{n}", height="stretch"):
                ui.eyebrow(f"{n:02d} | {c['pathway']}" + (" | Partner priority" if c["partner"] else ""))
                st.subheader(c["title"], anchor=False)
                st.write(c["objective"])
                with st.expander("How you could build it"):
                    st.markdown(
                        f"**Approach.** {c['approach']}\n\n**Deliverable.** {c['deliverable']}\n\n"
                        f"**Stretch goal.** {c['extension']}"
                    )

with judging:
    st.header("What the judges score", anchor=False)
    st.markdown(" · ".join(f"**{c}**" for c in pitch["criteria"]))
    ui.tbc(pitch["criteria_tbc"])
    st.header("From prototype to final pitch", anchor=False)
    for col, step in zip(st.columns(4), pitch["step"]):
        with col.container(border=True, key=f"card-{step['title']}", height="stretch"):
            ui.eyebrow(step["when"])
            st.subheader(step["title"], anchor=False)
            st.write(step["detail"])
            ui.tbc(step["tbc"])
    st.header("Awards", anchor=False)
    for award in pitch["award"]:
        st.markdown(f"**{award['group']}:** " + " · ".join(award["names"]))

with toolkit:
    for col, part in zip(st.columns(3), pitch["toolkit"]):
        with col.container(border=True, key=f"card-{part['title']}", height="stretch"):
            st.subheader(part["title"], anchor=False)
            st.markdown("\n".join(f"1. {item}" for item in part["items"]))
