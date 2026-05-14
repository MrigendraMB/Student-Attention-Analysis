import streamlit as st

def show():
    st.sidebar.title("🎓 Studention")
    st.sidebar.write(f"👤 {st.session_state.user}")

    st.title("Dashboard")

    col1, col2, col3 = st.columns(3)
    col1.metric("Avg Attention", "84.2%")
    col2.metric("Peak Engagement", "15 min")
    col3.metric("Focus Score", "High")

    st.divider()

    st.subheader("Navigation")

    c1, c2, c3, c4 = st.columns(4)

    if c1.button("Upload"):
        st.session_state.page = "upload"
        st.rerun()

    if c2.button("Analysis"):
        st.session_state.page = "analysis"
        st.rerun()

    if c3.button("Results"):
        st.session_state.page = "results"
        st.rerun()

    if c4.button("Reports"):
        st.session_state.page = "reports"
        st.rerun()

    if st.sidebar.button("Logout"):
        st.session_state.user = None
        st.session_state.page = "login"
        st.rerun()