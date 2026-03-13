import streamlit as st
from datetime import datetime

def render_footer():
    today = datetime.today().strftime("%a, %d %b %Y").upper()
    st.markdown(f"""
    <div class="footer">
        <div class="footer-left">⚡ LifeOS · Your Life, Quantified</div>
        <div class="footer-right">{today}</div>
    </div>
    """, unsafe_allow_html=True)
    