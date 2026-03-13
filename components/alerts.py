import streamlit as st
from data import get_alerts

def render_alerts():
    st.markdown('<div class="section-title">Alerts</div>', unsafe_allow_html=True)

    for alert in get_alerts():
        css = "alert-warning" if alert["type"] == "warning" else "alert-success"
        st.markdown(
            f'<div class="{css}">{alert["icon"]} {alert["message"]}</div>',
            unsafe_allow_html=True,
        )