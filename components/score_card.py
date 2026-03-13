import streamlit as st
import plotly.graph_objects as go
from data import get_life_score

def render_score_card():
    score = get_life_score()

    col_card, col_gauge = st.columns([3, 1])

    with col_card:
        st.markdown(f"""
        <div class="score-card">
            <div class="score-grade">{score["grade"]}</div>
            <div style="padding: 0 18px;">
                <div class="score-label">Overall Life Score</div>
                <div>
                    <span class="score-number">{score["score"]}</span>
                    <span class="score-denom">/{score["max"]}</span>
                </div>
            </div>
            <div class="score-bar-wrap">
                <div class="score-bar-track">
                    <div class="score-bar-fill" style="width:{score['score']}%"></div>
                </div>
                <div class="streak-text">
                    🔥 <span>{score["streak"]} streak</span>
                    &nbsp;&rarr;&nbsp;
                    {score["next_milestone"]} more to next milestone
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col_gauge:
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=score["score"],
            gauge={
                "axis": {"range": [0, 100], "tickcolor": "#3a3d55"},
                "bar":  {"color": "#3b82f6", "thickness": 0.22},
                "bgcolor": "#1a1d2e",
                "borderwidth": 0,
                "steps": [
                    {"range": [0,  50], "color": "#1e2030"},
                    {"range": [50, 75], "color": "#1a2a40"},
                    {"range": [75,100], "color": "#1a3050"},
                ],
            },
            number={
                "font": {
                    "color": "#1a1d2e" if st.session_state.get("theme","dark") == "light" else "#ffffff",
                    "size": 26
                },
                "suffix": "%"
            },
        ))
        # Fix text colour based on theme
        theme = st.session_state.get("theme", "dark")
        number_color = "#1a1d2e" if theme == "light" else "#ffffff"

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor ="rgba(0,0,0,0)",
            height=130,
            margin=dict(t=10, b=10, l=16, r=16),
            font=dict(color=number_color),
        )
        st.plotly_chart(fig, use_container_width=True)