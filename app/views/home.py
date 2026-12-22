import streamlit as st

from app import ui

with st.container(key="hero"):
    text, logo = st.columns([3, 2], vertical_alignment="center")
    with text:
        ui.eyebrow("Prudential x Standard Chartered x Crimson Education")
        st.title("Build with AI in two days.", anchor=False)
        st.html(f'<p class="meta">{ui.DATES} | Hong Kong | In person</p>')
    logo.image(str(ui.ROOT / "assets" / "crimson_logo_white.png"), width=200)
