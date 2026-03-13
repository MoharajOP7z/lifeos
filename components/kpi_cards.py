import streamlit as st
from data import get_kpi_data

def render_kpi_cards(kpis):
    cols = st.columns(6)
    keys = list(kpis.keys())

    for col, key in zip(cols, keys):
        kpi = kpis[key]
        arrow = "▲" if kpi["up"] else "▼"
        delta_cls = "d-up" if kpi["up"] else "d-down"

        with col:
            st.markdown(f"""
            <div class="kpi-card kpi-{key}">
                <div class="kpi-label">{kpi["label"]}</div>
                <div class="kpi-value">{kpi["value"]}</div>
                <div class="kpi-delta {delta_cls}">{arrow} {kpi["delta"]}</div>
            </div>
            """, unsafe_allow_html=True)