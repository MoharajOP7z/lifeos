import streamlit as st

def render_quick_actions():
    st.markdown('<div class="section-title">Quick Actions</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("➕ Transaction", use_container_width=True):
            st.toast("Transaction coming soon!", icon="💰")

    with col2:
        if st.button("✅ Log Habits", use_container_width=True):
            st.toast("Habits logged!", icon="✅")

    with col3:
        if st.button("🥗 Log Meal", use_container_width=True):
            st.toast("Meal logged!", icon="🥗")