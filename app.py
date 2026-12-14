from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="A little question for Seren",
    page_icon="💌",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Hide Streamlit's menu, header and footer so it feels like a card, not an app.
st.markdown(
    """
    <style>
      #MainMenu, header, footer,
      [data-testid="stToolbar"], [data-testid="stDecoration"],
      [data-testid="stStatusWidget"], [data-testid="stHeader"] {display:none !important;}
      .stApp {background:#ffe1e8;}
      .block-container, [data-testid="stMainBlockContainer"] {padding:0 !important; max-width:100% !important;}
      iframe {display:block; border:0;}
    </style>
    """,
    unsafe_allow_html=True,
)

# The envelope page itself lives in index.html, next to this file.
page = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
page = page.replace('<html lang="en">', '<html lang="en" data-theme="light">', 1)

components.html(page, height=740, scrolling=False)
