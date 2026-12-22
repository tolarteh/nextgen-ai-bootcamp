import streamlit as st

from app import day, ui

info = ui.content("help")
st.title("Resources & Help", anchor=False)
ui.cards([("app/views/qna.py", "Ask a mentor", "Send a question and see the answers other teams got.")])

tools = ui.content("tools")
st.header("AI tools", anchor=False)
st.write("Use Gemini during the bootcamp. The rest are for reference, with those not supported in Hong Kong at the end.")
st.markdown("\n".join(
    ["| Tool | Good for | Restrictions in Hong Kong |", "|---|---|---|"]
    + [f"| [{t['name']}]({t['url']}) | {t['use']} | {t['restriction']} |" for t in tools["tool"]]
))
ui.note(f"Restrictions come from public information on each provider's site, checked on {tools['checked']}. They can change.")

st.header("Career resources", anchor=False)
day.sessions("Career")

faq, support = st.columns(2, gap="large")
with faq:
    st.header("Frequently asked questions", anchor=False)
    for item in info["faq"]:
        with st.expander(f"**{item['q']}**"):
            st.write(item["a"])
with support:
    st.header("Technical support", anchor=False)
    for fix in info["fix"]:
        st.markdown(f"**{fix['problem']}.** {fix['try']}")
    st.write("Still stuck after ten minutes? Raise your hand or ask a mentor.")
    st.header("Organiser contact", anchor=False)
    st.write("At the event, look for the Crimson Education team at the registration desk.")
    if info["contact"]:
        st.markdown(f"**{info['contact']}**")
    else:
        ui.tbc("Email and phone to be confirmed")
