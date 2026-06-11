"""Session-state defaults and small helpers."""
import streamlit as st
import time


DEFAULTS = {
    "logged_in":           False,
    "auth_mode":           "login",
    "user_name":           "",
    "user_email":          "",
    "token":               None,      # JWT token from Flask
    "uploaded_files":      [],
    "analysis_progress":   0,
    "detection_threshold": 74,
    "current_session_id":  None,      # current video session id
}


def init_state() -> None:
    for k, v in DEFAULTS.items():
        st.session_state.setdefault(k, v)


def logout() -> None:
    from streamlit_cookies_controller import CookieController
    cookie = st.session_state.get("cookie") or CookieController(override_expires=True)
    cookie.remove("token")
    cookie.remove("username")
    cookie.remove("email")

    time.sleep(0.3)
    
    st.session_state.logged_in = False
    st.session_state.token = None
    st.session_state.user_name = ""
    st.session_state.user_email = ""
    st.session_state.analysis_progress = 0
    st.session_state.uploaded_files = []
    st.session_state.current_session_id = None

    st.rerun()
