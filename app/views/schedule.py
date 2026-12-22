import streamlit as st

from app import ui

ui.eyebrow("Programme")
st.title("Two days, hour by hour", anchor=False)
st.caption("All times are Hong Kong time (HKT).")

now = ui.now_hkt()
days = ui.content("schedule")["day"]
for tab, day in zip(st.tabs([d["name"] for d in days]), days):
    items = day["item"]
    starts = [f"{day['date']} {i['time']}" for i in items] + [f"{day['date']} 23:59"]
    current = now.strftime("%Y-%m-%d %H:%M")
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
    tab.subheader(day["label"], anchor=False)
    tab.html("".join(rows))
