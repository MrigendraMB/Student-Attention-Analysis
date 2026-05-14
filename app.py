import streamlit as st
from pages import login, register, dashboard, upload, analysis, results, reports

st.set_page_config(page_title="Studention", layout="wide")

# Session init
if "page" not in st.session_state:
    st.session_state.page = "login"

if "user" not in st.session_state:
    st.session_state.user = None


def router():
    page = st.session_state.page

    if page == "login":
        login.show()
    elif page == "register":
        register.show()
    elif page == "dashboard":
        dashboard.show()
    elif page == "upload":
        upload.show()
    elif page == "analysis":
        analysis.show()
    elif page == "results":
        results.show()
    elif page == "reports":
        reports.show()


router()