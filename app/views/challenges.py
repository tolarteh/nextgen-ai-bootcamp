import streamlit as st

from app import ui

ui.eyebrow("Module 1")
st.title("Pick your challenge", anchor=False)
st.write("Each team chooses one of ten real-world problems and builds an AI prototype for it by Sunday morning.")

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
