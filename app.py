import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Guess The Number - Chess Victory Edition",
    page_icon="♞",
    layout="centered",
)

# Load the game's HTML/CSS/JS file sitting next to this script
html_path = Path(__file__).parent / "index.html"
game_html = html_path.read_text(encoding="utf-8")

# Render it inside Streamlit as an embedded component (iframe)
components.html(game_html, height=700, scrolling=False)
