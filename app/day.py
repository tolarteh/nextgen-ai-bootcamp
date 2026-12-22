"""One programme day: venue, hour-by-hour schedule, and materials for each session."""
import streamlit as st

from app import ui


def show(n: int) -> None:
    day = ui.content("schedule")["day"][n - 1]
    st.title(f"{day['name']}: {day['title']}", anchor=False)
    ui.venue(day)
    ui.cards([
        ("app/views/challenges.py", "AI Innovation Challenge", "The ten problems, how judging works and what to submit."),
        ("app/views/resources_help.py", "AI tools", "What you can use in Hong Kong, starting with Gemini."),
        ("app/views/qna.py", "Ask a mentor", "Stuck? Send a question and see the answers."),
    ])
    st.subheader("Sessions and materials", anchor=False)
    sessions(day["name"])
    st.subheader("Schedule", anchor=False)
    timeline(day)


def timeline(day: dict) -> None:
    ui.note("All times are Hong Kong time (HKT).")
    items = day["item"]
    starts = [f"{day['date']} {i['time']}" for i in items] + [f"{day['date']} 23:59"]
    current = ui.now_hkt().strftime("%Y-%m-%d %H:%M")
    rows = []
    for i, item in enumerate(items):
        classes = ["slot", item["kind"].lower()]
        if starts[i] <= current < starts[i + 1]:
            classes.append("now")
        rows.append(
            f'<div class="{" ".join(classes)}"><div class="t">{item["time"]}</div>'
            f'<div><b>{item["title"]}</b><span class="kind">{item["kind"]}</span>'
            f'<p>{item["focus"]}</p></div></div>'
        )
    st.html("".join(rows))


def sessions(section: str) -> None:
    """Materials of every module listed under this section in materials.toml."""
    ui.note("Links open as each session is published. Tick the checklist to track your team's progress.")
    for m in ui.content("materials")["module"]:
        if section not in m["sections"]:
            continue
        with st.expander(f"**{m['name']}: {m['title']}**"):
            ui.note(f"{m['when']} | {m['speaker']}")
            st.markdown(f"**Objective.** {m['objective']}")
            links, checklist = st.columns(2, gap="large")
            links.markdown("**Resources**")
            for r in m["resources"]:
                label = r["label"] if r["url"] else f"{r['label']} (soon)"
                links.link_button(label, r["url"] or "#", disabled=not r["url"], width="stretch")
            links.markdown("**Key takeaways**\n" + "".join(f"\n- {t}" for t in m["takeaways"]))
            checklist.markdown("**Before you leave the session**")
            done = [
                checklist.checkbox(item, key=f"{m['name']}-{item}", wrap=True, persist_state="session")
                for item in m["exit"]
            ]
            checklist.progress(sum(done) / len(done), text=f"{sum(done)} of {len(done)} done")
