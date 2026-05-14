import streamlit as st
from utils.auth import login_user

def show():
    st.title("🎓 Studention")

    col1, col2 = st.columns([1.2, 1])

    with col1:
        st.header("Attention into Insight")
        st.write("AI-powered engagement analytics.")

    with col2:
        st.subheader("Login")

        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Sign In", use_container_width=True):
            user = login_user(email, password)

            if user:
                st.session_state.user = user
                st.session_state.page = "dashboard"
                st.rerun()
            else:
                st.error("Invalid credentials")

        if st.button("Create Account"):
            st.session_state.page = "register"
            st.rerun()