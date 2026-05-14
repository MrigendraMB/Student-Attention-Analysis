import streamlit as st
from utils.auth import register_user

def show():
    st.title("Create Account")

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Register", use_container_width=True):
        success = register_user(name, email, password)

        if success:
            st.success("Account created!")
            st.session_state.page = "login"
            st.rerun()
        else:
            st.error("User already exists")

    if st.button("Back"):
        st.session_state.page = "login"
        st.rerun()