from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Inequality Frontier", layout="wide")
st.markdown("<style>.block-container{padding:1rem}header[data-testid='stHeader']{display:none}</style>", unsafe_allow_html=True)
components.html(Path(__file__).with_name("index.html").read_text(encoding="utf-8"), height=940, scrolling=True)
