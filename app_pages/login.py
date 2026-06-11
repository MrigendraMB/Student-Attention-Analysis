"""
Login / Sign-up page — connected to Flask backend.
"""
import streamlit as st
import requests
import streamlit.components.v1 as components
import time

BASE_URL = "http://127.0.0.1:5000"


def render() -> None:
    mode = st.session_state.get("auth_mode", "login")

    hero, form = st.columns([5, 6], gap="large")

    # ── Left hero panel ──────────────────────────────────────────────────────
    with hero:
        if mode == "login":
            headline = "Attention into<br><span class='accent'>Insight.</span>"
            sub      = ("Experience the high-end editorial interface designed "
                        "for focused academic excellence.")
            quote    = ('"The interface disappears to let the data take '
                        'center stage."')
            author   = "StudenTion AI Curator"
        else:
            headline = "Join the Future<br>of <span class='accent'>Learning.</span>"
            sub      = ("Access an intelligent curation of educational resources "
                        "tailored precisely to your academic journey.")
            quote    = '"Joined by 12k+ students this semester."'
            author   = "StudenTion Community"

        st.markdown(
            f"""
            <div class="auth-hero">
              <div class="logo">
                <div class="box"><span class='msi' style='font-size:22px;color:#fff;'>school</span></div>
                <span>StudenTion</span>
              </div>
              <div>
                <h1>{headline}</h1>
                <p class="lede">{sub}</p>
              </div>
              <blockquote>
                {quote}
                <footer>— {author}</footer>
              </blockquote>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ── Right form panel ─────────────────────────────────────────────────────
    with form:
        _, inner, _ = st.columns([1, 6, 1])
        with inner:
            if mode == "login":
                _login_form()
            else:
                _signup_form()


# ─────────────────────────────────────────────────────────────────────────────
def _login_form() -> None:
    st.markdown('<h2 class="auth-title">Welcome Back</h2>', unsafe_allow_html=True)
    st.markdown(
        '<p class="auth-subtitle">Sign in to your intelligent learning environment.</p>',
        unsafe_allow_html=True,
    )

    with st.form("login_form", clear_on_submit=False, border=False):
        st.markdown('<span class="field-label">Username</span>', unsafe_allow_html=True)
        st.text_input(
            "Username",
            placeholder="Enter your username",
            label_visibility="collapsed",
            key="_login_username",
        )

        st.markdown(
            """
            <div style="display:flex;justify-content:space-between;align-items:baseline;">
              <span class="field-label">Password</span>
              <a class="auth-link" style="font-size:0.78rem;" href="#">Forgot password?</a>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.text_input(
            "Password",
            type="password",
            placeholder="Enter your password",
            label_visibility="collapsed",
            key="_login_pw",
        )

        st.checkbox("Keep me signed in", key="_keep_signed", value=False)

        st.markdown('<div class="brand-btn">', unsafe_allow_html=True)
        submitted = st.form_submit_button("Sign in  →", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        if submitted:
            username = st.session_state._login_username
            password = st.session_state._login_pw

            if not username or not password:
                st.error("Please enter username and password!")
            else:
                # Call Flask login endpoint
                try:
                    response = requests.post(
                        f"{BASE_URL}/login",
                        json={"username": username, "password": password}
                    )

                    if response.status_code == 200:
                        data = response.json()

                        st.session_state.token = data["access_token"]
                        st.session_state.user_name = data["username"]
                        st.session_state.user_email = data["email"]
                        st.session_state.logged_in = True

                        cookie = st.session_state.cookie

                        one_year = 365 * 24 * 60 * 60

                        cookie.set("token", data["access_token"], max_age=one_year)
                        cookie.set("username", data["username"], max_age=one_year)
                        cookie.set("email", data["email"], max_age=one_year)

                        time.sleep(0.4)
                        st.rerun()
                    else:
                        st.error("Invalid username or password!")

                except Exception as e:
                    st.error(f"Cannot connect to server. Is Flask running?")

    st.markdown('<div class="auth-divider">or continue with</div>', unsafe_allow_html=True)

    st.markdown(
        '<p class="auth-foot">Don\'t have an account yet?</p>',
        unsafe_allow_html=True,
    )

    st.markdown('<div class="ghost-btn">', unsafe_allow_html=True)
    if st.button("Create an account instead", use_container_width=True, key="_to_signup"):
        st.session_state.auth_mode = "signup"
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
def _signup_form() -> None:
    st.markdown('<h2 class="auth-title">Create your account</h2>', unsafe_allow_html=True)
    st.markdown(
        '<p class="auth-subtitle">Start your intelligent learning experience today.</p>',
        unsafe_allow_html=True,
    )

    with st.form("signup_form", border=False):
        st.markdown('<span class="field-label">Username</span>', unsafe_allow_html=True)
        st.text_input("Username", placeholder="Choose a username",
                      label_visibility="collapsed", key="_reg_username")

        st.markdown('<span class="field-label">University email</span>', unsafe_allow_html=True)
        st.text_input("University email", placeholder="name@university.edu",
                      label_visibility="collapsed", key="_reg_email")

        st.markdown('<span class="field-label">Password</span>', unsafe_allow_html=True)
        st.text_input("Password", type="password", placeholder="At least 8 characters",
                      label_visibility="collapsed", key="_reg_pw")

        st.markdown('<div class="brand-btn">', unsafe_allow_html=True)
        submitted = st.form_submit_button("Create account", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        if submitted:
            username = st.session_state._reg_username
            email = st.session_state._reg_email
            password = st.session_state._reg_pw

            if not username or not email or not password:
                st.error("Please fill all fields!")
            else:
                # Call Flask register endpoint
                try:
                    response = requests.post(
                        f"{BASE_URL}/register",
                        json={
                            "username": username,
                            "email": email,
                            "password": password
                        }
                    )

                    if response.status_code == 201:
                        st.success("Account created! Please sign in.")
                        st.session_state.auth_mode = "login"
                        st.rerun()
                    else:
                        error = response.json().get("error", "Registration failed!")
                        st.error(error)

                except Exception as e:
                    st.error(f"Error: {e}")

    st.markdown('<div class="ghost-btn">', unsafe_allow_html=True)
    if st.button("← Back to sign in", use_container_width=True, key="_to_login"):
        st.session_state.auth_mode = "login"
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)