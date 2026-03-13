import streamlit as st


def inject_styles():
    theme = st.session_state.get("theme", "dark")

    if theme == "light":
        st.markdown("""
        <style>
        .stApp { background-color: #f0f2f8 !important; }
        [data-testid="stSidebar"] {
            background: #ffffff !important;
            border-right: 1px solid #e2e4f0 !important;
        }
        .page-title     { color: #1a1d2e !important; }
        .page-subtitle  { color: #9ca3af !important; }
        .date-badge     { background: #ffffff !important; border-color: #e2e4f0 !important; color: #6b7280 !important; }
        .score-card     { background: #ffffff !important; border-color: #e2e4f0 !important; }
        .score-grade    { color: #1a1d2e !important; border-color: #e2e4f0 !important; }
        .score-number   { color: #1a1d2e !important; }
        .score-denom    { color: #9ca3af !important; }
        .score-label    { color: #9ca3af !important; }
        .score-bar-track{ background: #e2e4f0 !important; }
        .streak-text    { color: #9ca3af !important; }
        .section-title  { color: #9ca3af !important; }
        .insight-card   { background: #ffffff !important; border-color: #e2e4f0 !important; }
        .insight-text   { color: #4b5563 !important; }
        .insight-text b { color: #1a1d2e !important; }
        .logo-text      { color: #1a1d2e !important; }
        .nav-section    { color: #9ca3af !important; }
        .nav-item       { color: #6b7280 !important; }
        .footer         { border-color: #e2e4f0 !important; }
        .footer-left, .footer-right { color: #9ca3af !important; }
        [data-testid="stSidebar"] .stRadio label { color: #6b7280 !important; }
        [data-testid="stSidebar"] .stRadio label:hover { background: #f0f2f8 !important; }
        [data-testid="stSidebar"] .stColumns .stButton > button {
            background: #f0f2f8 !important;
            border-color: #e2e4f0 !important;
            color: #6b7280 !important;
        }
        </style>
        """, unsafe_allow_html=True)

    elif theme == "system":
        st.markdown("""
        <style>
        @media (prefers-color-scheme: light) {
            .stApp { background-color: #f0f2f8 !important; }
            [data-testid="stSidebar"] { background: #ffffff !important; }
            .page-title  { color: #1a1d2e !important; }
            .score-card  { background: #ffffff !important; }
            .score-grade { color: #1a1d2e !important; }
            .score-number{ color: #1a1d2e !important; }
            .logo-text   { color: #1a1d2e !important; }
        }
        @media (prefers-color-scheme: dark) {
            .stApp { background-color: #0e0f14 !important; }
            [data-testid="stSidebar"] { background: #13141c !important; }
            .page-title { color: #e8e8f0 !important; }
        }
        </style>
        """, unsafe_allow_html=True)

    else:
        # Dark — default
        st.markdown("""
        <style>
        .stApp { background-color: #0e0f14 !important; }
        [data-testid="stSidebar"] {
            background: #13141c !important;
            border-right: 1px solid #2a2d45 !important;
        }
        .page-title { color: #e8e8f0 !important; }
        </style>
        """, unsafe_allow_html=True)

    # Always inject base CSS
    st.markdown(CSS, unsafe_allow_html=True)


CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@400;500&display=swap');

/* ── HIDE STREAMLIT CHROME ──────────────────────── */
#MainMenu        { visibility: hidden; }
footer           { visibility: hidden; }
.block-container { padding-top: 1.5rem !important; }

/* Keep sidebar toggle arrow visible */
[data-testid="collapsedControl"]          { visibility: visible !important; }
[data-testid="stSidebarCollapsedControl"] { visibility: visible !important; }

/* ── SIDEBAR ────────────────────────────────────── */
.logo-wrap {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 4px 0 20px;
}
.logo-icon {
    width: 34px; height: 34px;
    border-radius: 9px;
    background: linear-gradient(135deg, #f97316, #ef4444);
    display: flex; align-items: center; justify-content: center;
    font-size: 17px;
}
.logo-text {
    font-family: 'Syne', sans-serif;
    font-size: 19px;
    font-weight: 800;
    color: #ffffff;
}
.nav-section {
    font-size: 10px;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: #2a2d45;
    padding: 12px 12px 4px;
    font-weight: 600;
}
.nav-item {
    display: flex;
    align-items: center;
    gap: 11px;
    padding: 9px 12px;
    border-radius: 9px;
    margin-bottom: 3px;
    font-size: 14px;
    font-weight: 500;
    color: #6b7280;
    border: 1px solid transparent;
}
.nav-item.active {
    background: #1e3a5e22;
    color: #60a5fa;
    border-color: #1e3a5e;
}

/* ── SIDEBAR RADIO NAV ──────────────────────────── */
[data-testid="stSidebar"] .stRadio > div {
    gap: 2px !important;
}
[data-testid="stSidebar"] .stRadio label {
    padding: 9px 12px;
    border-radius: 9px;
    cursor: pointer;
    font-size: 14px !important;
    color: #6b7280 !important;
    width: 100%;
    transition: all 0.15s;
    border: 1px solid transparent;
}
[data-testid="stSidebar"] .stRadio label:hover {
    background: #1e2030;
    color: #e8e8f0 !important;
}
[data-testid="stSidebar"] input[type="radio"] {
    display: none !important;
}

/* ── THEME BUTTONS ──────────────────────────────── */
[data-testid="stSidebar"] .stColumns .stButton > button {
    background: #1e2030 !important;
    border: 1px solid #2a2d45 !important;
    border-radius: 12px !important;
    color: #9ca3af !important;
    font-size: 11px !important;
    padding: 10px 4px !important;
    line-height: 1.6 !important;
    text-align: center !important;
    justify-content: center !important;
    height: 58px !important;
    width: 100% !important;
    white-space: pre-line !important;
}
[data-testid="stSidebar"] .stColumns .stButton > button:hover {
    background: #252840 !important;
    border-color: #3b82f6 !important;
    color: #ffffff !important;
    transform: none !important;
}
.theme-active-dot {
    width: 6px; height: 6px;
    border-radius: 50%;
    background: #3b82f6;
    margin: 4px auto 0;
}

/* ── SIDEBAR OTHER BUTTONS ──────────────────────── */
[data-testid="stSidebar"] .stButton > button {
    background: #1a1d2e !important;
    border: 1px solid #2a2d45 !important;
    color: #9ca3af !important;
    border-radius: 9px !important;
    font-size: 13px !important;
    width: 100% !important;
    text-align: left !important;
    justify-content: flex-start !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: #252840 !important;
    color: #ffffff !important;
    transform: none !important;
}

/* ── HEADER ─────────────────────────────────────── */
.header-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1.4rem;
}
.page-title {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: #ffffff;
    margin: 0;
}
.page-subtitle {
    font-size: 10px;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: #3a3d55;
    margin-top: 3px;
}
.date-badge {
    background: #1a1d2e;
    border: 1px solid #2a2d45;
    border-radius: 8px;
    padding: 8px 16px;
    font-size: 12px;
    color: #7c7f9a;
    letter-spacing: 1px;
}

/* ── LIFE SCORE CARD ────────────────────────────── */
.score-card {
    background: linear-gradient(135deg, #1a1d2e, #161825);
    border: 1px solid #2a2d45;
    border-radius: 16px;
    padding: 22px 26px;
    display: flex;
    align-items: center;
    gap: 20px;
    margin-bottom: 1rem;
}
.score-grade {
    font-family: 'Syne', sans-serif;
    font-size: 3.4rem;
    font-weight: 800;
    color: #ffffff;
    padding-right: 20px;
    border-right: 1px solid #2a2d45;
    line-height: 1;
}
.score-number {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 700;
    color: #ffffff;
}
.score-denom   { font-size: 1rem; color: #4a4d6a; }
.score-label   { font-size: 10px; letter-spacing: 2px; text-transform: uppercase; color: #4a4d6a; margin-bottom: 2px; }
.score-bar-wrap{ flex: 1; }
.score-bar-track {
    background: #1e2030;
    border-radius: 100px;
    height: 7px;
    overflow: hidden;
}
.score-bar-fill {
    height: 100%;
    border-radius: 100px;
    background: linear-gradient(90deg, #3b82f6, #8b5cf6, #ec4899);
}
.streak-text { font-size: 12px; color: #4a4d6a; margin-top: 7px; }
.streak-text span { color: #f97316; font-weight: 600; }

/* ── KPI CARDS ──────────────────────────────────── */
.kpi-card {
    border-radius: 12px;
    padding: 14px 16px;
    position: relative;
    overflow: hidden;
}
.kpi-card::after {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    border-radius: 12px 12px 0 0;
}
.kpi-income   { background: #0d2318; border: 1px solid #1a4a32; }
.kpi-income::after   { background: #22c55e; }
.kpi-expenses { background: #2a0d15; border: 1px solid #5a1a2a; }
.kpi-expenses::after { background: #ef4444; }
.kpi-habits   { background: #1a0d2e; border: 1px solid #3a1a5e; }
.kpi-habits::after   { background: #8b5cf6; }
.kpi-streak   { background: #2a1a08; border: 1px solid #5a3a12; }
.kpi-streak::after   { background: #f97316; }
.kpi-calories { background: #2a1a08; border: 1px solid #4a2a10; }
.kpi-calories::after { background: #f59e0b; }
.kpi-protein  { background: #0d1a2e; border: 1px solid #1a3a5e; }
.kpi-protein::after  { background: #3b82f6; }

.kpi-label {
    font-size: 10px;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: #6b7280;
    margin-bottom: 5px;
}
.kpi-value {
    font-family: 'Syne', sans-serif;
    font-size: 1.4rem;
    font-weight: 700;
    color: #ffffff;
    line-height: 1;
}
.kpi-delta { font-size: 11px; margin-top: 5px; }
.d-up      { color: #22c55e; }
.d-down    { color: #ef4444; }

/* ── SECTION TITLE ──────────────────────────────── */
.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: #3a3d55;
    margin-bottom: 12px;
}

/* ── AI INSIGHT ─────────────────────────────────── */
.insight-card {
    background: linear-gradient(135deg, #0f1729, #13141c);
    border: 1px solid #1e3a5e;
    border-radius: 16px;
    padding: 18px 20px;
}
.insight-hdr {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 14px;
}
.pulse-dot {
    width: 7px; height: 7px;
    border-radius: 50%;
    background: #3b82f6;
    animation: pulse 2s ease-in-out infinite;
}
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50%       { opacity: 0.3; }
}
.insight-title {
    font-family: 'Syne', sans-serif;
    font-size: 12px;
    font-weight: 700;
    color: #60a5fa;
    letter-spacing: 1px;
    text-transform: uppercase;
}
.insight-row {
    display: flex;
    gap: 9px;
    align-items: flex-start;
    margin-bottom: 10px;
}
.insight-bullet {
    width: 4px; height: 4px;
    border-radius: 50%;
    background: #3b82f6;
    margin-top: 6px;
    flex-shrink: 0;
}
.insight-text   { font-size: 13px; color: #9ca3af; line-height: 1.55; }
.insight-text b { color: #e2e8f0; }

/* ── ALERTS ─────────────────────────────────────── */
.alert-warning {
    background: #1f1500;
    border: 1px solid #78350f;
    border-left: 3px solid #f59e0b;
    border-radius: 10px;
    padding: 11px 15px;
    margin-bottom: 8px;
    font-size: 13px;
    color: #fcd34d;
    line-height: 1.5;
}
.alert-success {
    background: #0a1f0d;
    border: 1px solid #14532d;
    border-left: 3px solid #22c55e;
    border-radius: 10px;
    padding: 11px 15px;
    margin-bottom: 8px;
    font-size: 13px;
    color: #86efac;
    line-height: 1.5;
}

/* ── MAIN BUTTONS ───────────────────────────────── */
.stButton > button {
    background: #1a1d2e !important;
    border: 1px solid #2a2d45 !important;
    color: #e8e8f0 !important;
    border-radius: 10px !important;
    font-size: 13px !important;
    width: 100% !important;
    transition: all 0.2s ease !important;
}
.stButton > button:hover {
    background: #252840 !important;
    border-color: #4a4d6a !important;
    color: #ffffff !important;
    transform: translateY(-1px) !important;
}

/* ── FOOTER ─────────────────────────────────────── */
.footer {
    margin-top: 2rem;
    padding: 14px 0 4px;
    border-top: 1px solid #1e2030;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.footer-left  { font-size: 11px; letter-spacing: 2px; text-transform: uppercase; color: #2a2d45; }
.footer-right { font-size: 11px; color: #2a2d45; }

</style>
"""