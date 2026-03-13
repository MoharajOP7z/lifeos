
import streamlit as st
from datetime import datetime, timedelta

def render_navigation():
    if "page" not in st.session_state:
        st.session_state.page = "Dashboard"
    if "theme" not in st.session_state:
        st.session_state.theme = "dark"

    with st.sidebar:

        # ── Logo ──────────────────────────────────────
        st.markdown("""
        <div class="logo-wrap">
            <div class="logo-icon">⚡</div>
            <div class="logo-text">LifeOS</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        # ── Page Nav ──────────────────────────────────
        options = ["🏠  Home", "💰  Finance", "✅  Habits", "🥗  Diet", "📊  Dashboard"]

        # Find current page index so radio remembers selection
        page_names = [o.split("  ")[1] for o in options]
        current_index = page_names.index(st.session_state.page) if st.session_state.page in page_names else 4

        page = st.radio(
            "Menu",
            options=options,
            index=current_index,
            label_visibility="collapsed",
        )
        st.session_state.page = page.split("  ")[1]
        
        st.markdown("---")

        # ── Theme Toggle (3 buttons) ───────────────────
        st.markdown('<div class="nav-section">Theme</div>', unsafe_allow_html=True)

        current = st.session_state.theme
        t1, t2, t3 = st.columns(3)

        with t1:
            if st.button("💻\nSystem", key="t_system", use_container_width=True):
                st.session_state.theme = "system"
                st.rerun()
            if current == "system":
                st.markdown('<div class="theme-active-dot"></div>', unsafe_allow_html=True)

        with t2:
            if st.button("☀️\nLight", key="t_light", use_container_width=True):
                st.session_state.theme = "light"
                st.rerun()
            if current == "light":
                st.markdown('<div class="theme-active-dot"></div>', unsafe_allow_html=True)

        with t3:
            if st.button("🌙\nDark", key="t_dark", use_container_width=True):
                st.session_state.theme = "dark"
                st.rerun()
            if current == "dark":
                st.markdown('<div class="theme-active-dot"></div>', unsafe_allow_html=True)

        st.markdown("---")

        # ── This Week ─────────────────────────────────
        st.markdown('<div class="nav-section">This Week</div>', unsafe_allow_html=True)
        today = datetime.today()
        for i in range(7):
            d = today - timedelta(days=6 - i)
            active = "active" if i == 6 else ""
            st.markdown(
                f'<div class="nav-item {active}" style="font-size:13px;">'
                f'📅 &nbsp; {d.strftime("%a %d %b")}'
                f'</div>',
                unsafe_allow_html=True,
            )
