import streamlit as st
from datetime import datetime


def render_header(title="Dashboard", subtitle="Your Life · Today"):
    today = datetime.today().strftime("%a, %d %b %Y").upper()
    st.markdown(f"""
    <div class="header-row">
        <div>
            <div class="page-title">{title}</div>
            <div class="page-subtitle">{subtitle}</div>
        </div>
        <div class="date-badge">📅 {today}</div>
    </div>
    """, unsafe_allow_html=True)