import streamlit as st
from data import get_ai_insights

def render_ai_insight():
    st.markdown('<div class="section-title">AI Insight</div>', unsafe_allow_html=True)

    insights = get_ai_insights()

    st.markdown("""
    <div class="insight-card">
        <div class="insight-hdr">
            <div class="pulse-dot"></div>
            <div class="insight-title">AI Insight</div>
        </div>
    """, unsafe_allow_html=True)

    for item in insights:
        st.markdown(f"""
        <div class="insight-row">
            <div class="insight-bullet"></div>
            <div class="insight-text">
                <b>{item["bold"]}</b> {item["text"]}
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)