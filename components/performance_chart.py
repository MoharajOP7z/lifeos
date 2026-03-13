import streamlit as st
import plotly.graph_objects as go
from data import get_performance_data

def render_performance_chart():
    st.markdown('<div class="section-title">30-Day Performance</div>', unsafe_allow_html=True)

    df = get_performance_data()

    traces = {
        "income":   {"color": "#22c55e", "fill": "rgba(34,197,94,0.08)"},
        "habits":   {"color": "#8b5cf6", "fill": "rgba(139,92,246,0.08)"},
        "calories": {"color": "#f59e0b", "fill": "rgba(245,158,11,0.08)"},
        "streak":   {"color": "#f97316", "fill": "rgba(249,115,22,0.08)"},
    }

    fig = go.Figure()
    
    for key, meta in traces.items():
        series = df[key]
        norm = (series - series.min()) / (series.max() - series.min() + 1e-9)
        
        fig.add_trace(go.Scatter(
            x=df["date"],
            y=norm,
            name=key.capitalize(),
            mode="lines",
            line=dict(color=meta["color"], width=2, shape="spline"),
            fill="tozeroy",
            fillcolor=meta["fill"],
            ))

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor ="rgba(0,0,0,0)",
        height=220,
        margin=dict(t=8, b=20, l=0, r=10),
        legend=dict(
            orientation="h", y=1.1, x=0,
            font=dict(color="#6b7280", size=11),
            bgcolor="rgba(0,0,0,0)",
        ),
        xaxis=dict(showgrid=False, tickfont=dict(color="#3a3d55", size=10), tickformat="%b %d"),
        yaxis=dict(showgrid=False, showticklabels=False),
        hovermode="x unified",
    )

    st.plotly_chart(fig, use_container_width=True)