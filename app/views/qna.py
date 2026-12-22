import streamlit as st

from app import qna, ui

TEAMS = ["Not in a team yet"] + [f"Team {n}" for n in range(1, 11)]
TOPICS = ["Challenges", "Notebooks and code", "Pitching", "Resume", "Logistics", "Other"]

store = qna.get_store()
ui.eyebrow("Q&A")
st.title("Ask the mentors", anchor=False)
ask, desk = st.tabs(["Questions", "Mentor desk"])

with ask:
    ui.note("Everyone can read this page: leave out names, phone numbers and other personal details.")
    with st.form("ask", clear_on_submit=True, border=False):
        team, topic = st.columns(2)
        row = {"team": team.selectbox("Team", TEAMS), "topic": topic.selectbox("Topic", TOPICS)}
        question = st.text_area("Your question", placeholder="What are you stuck on?", required=True)
        if st.form_submit_button("Send question", type="primary") and question.strip():
            store.add(qna.new_question(question=question.strip(), **row))
            st.toast("Sent. A mentor will answer here.", icon=":material/check_circle:")

    only_open = st.toggle("Only questions still waiting")
    for q in sorted(store.all(), key=lambda q: q["asked_at"], reverse=True):
        if only_open and q["answer"]:
            continue
        with st.container(border=True, key=f"card-{q['id']}"):
            ui.eyebrow(f"{q['topic']} | {q['team']} | {q['asked_at'][-5:]}")
            st.markdown(f"**{q['question']}**")
            if q["answer"]:
                st.info(q["answer"], icon=":material/forum:")
            else:
                ui.note("Waiting for a mentor")

with desk:
    passcode = qna.secret("mentor_passcode") or "demo"
    if passcode == "demo":
        st.info("Demo mode: the mentor passcode is **demo**.", icon=":material/info:")
    if st.text_input("Mentor passcode", type="password") == passcode:
        mentor = st.text_input("Your name as shown to students", value="Mentor")
        waiting = [q for q in store.all() if not q["answer"]]
        ui.note(f"{len(waiting)} questions waiting")
        for q in waiting:
            with st.form(f"answer-{q['id']}", border=True):
                ui.eyebrow(f"{q['topic']} | {q['team']}")
                st.markdown(f"**{q['question']}**")
                answer = st.text_area("Answer", key=f"a-{q['id']}", label_visibility="collapsed")
                if st.form_submit_button("Publish answer") and answer.strip():
                    stamp = ui.now_hkt().strftime("%Y-%m-%d %H:%M")
                    store.answer(q["id"], answer=answer.strip(), answered_by=mentor, answered_at=stamp)
                    st.rerun()
