import streamlit as st
from data import get_kpi_data
from styles import inject_styles
from components import (
    render_navigation,
    render_header,
    render_kpi_cards,
    render_score_card,
    render_performance_chart,
    render_ai_insight,
    render_alerts,
    render_quick_actions,
    render_footer,
)

st.set_page_config(
    page_title="LifeOS Dashboard",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_styles()

kpis = get_kpi_data()

render_navigation()

page = st.session_state.get("page", "Dashboard")

if page == "Dashboard":
    render_header()
    render_score_card()
    render_kpi_cards(kpis)
    st.markdown("<hr>", unsafe_allow_html=True)
    col_chart, col_insight = st.columns([3, 2])
    with col_chart:
        render_performance_chart()
    with col_insight:
        render_ai_insight()
    st.markdown("<hr>", unsafe_allow_html=True)
    col_alerts, col_actions = st.columns([3, 2])
    with col_alerts:
        render_alerts()
    with col_actions:
        render_quick_actions()
    st.markdown("<br>", unsafe_allow_html=True)
    render_footer()

elif page == "Home":
    render_header("Home", "Welcome Back")
    st.info("🏠 Home page — coming soon!")

elif page == "Finance":
    render_header("Finance", "Track Your Money")
    st.info("💰 Finance page — coming soon!")

elif page == "Habits":
    render_header("Habits", "Build Your Streaks")
    st.info("✅ Habits page — coming soon!")

elif page == "Diet":
    render_header("Diet", "Fuel Your Body")
    st.info("🥗 Diet page — coming soon!")