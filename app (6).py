from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Dọn ảnh bằng cách vuốt", page_icon="🖼️", layout="centered")
st.markdown(
    "<style>header,footer{visibility:hidden}.block-container{padding:0 0 0 0}</style>",
    unsafe_allow_html=True,
)
html = Path(__file__).with_name("vuot-anh.html").read_text(encoding="utf-8")
components.html(html, height=900, scrolling=True)
