# pages/register.py
import streamlit as st
from utils.auth import register_user

def show():
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    
    left_col, right_col = st.columns([1, 1])
    
    with left_col:
        st.markdown("""
        <div class="login-left">
            <h1>🎓 StudenTion</h1>
            <h2>Join the Future of Learning.</h2>
            <p class="tagline">Access an intelligent curation of educational resources tailored precisely to your academic journey.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with right_col:
        st.markdown('<div class="login-right"><div class="login-header"><h2>Create your account</h2><p>Start your intelligent learning experience today.</p></div>', unsafe_allow_html=True)
        
        with st.form("register_form"):
            name = st.text_input("FULL NAME", placeholder="Alex Johnson")
            email = st.text_input("UNIVERSITY EMAIL", placeholder="name@university.edu")
            password = st.text_input("PASSWORD", type="password", placeholder="Password (min. 6 characters)")
            
            if st.form_submit_button("Create Account", use_container_width=True):
                if name and email and password:
                    if "@" not in email or "." not in email:
                        st.markdown('<div class="alert-error">❌ Please enter a valid email address.</div>', unsafe_allow_html=True)
                    elif len(password) < 6:
                        st.markdown('<div class="alert-warning">⚠️ Password should be at least 6 characters.</div>', unsafe_allow_html=True)
                    elif register_user(name, email, password):
                        st.markdown('<div class="alert-success">✅ Account created! Redirecting...</div>', unsafe_allow_html=True)
                        st.session_state.page = "login"
                        st.rerun()
                    else:
                        st.markdown('<div class="alert-error">❌ User already exists.</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="alert-warning">⚠️ Please fill in all fields.</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="divider-text"><span>OR</span></div>', unsafe_allow_html=True)
        
        if st.button("🌐 Sign in with Google", use_container_width=True):
            st.info("Google authentication coming soon!")
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div style="text-align:center; margin-top:1.5rem; font-size:0.75rem; color:#999;">By creating an account, you agree to StudenTion\'s Terms of Service and Privacy Policy.</div>', unsafe_allow_html=True)
        
        if st.button("Sign in", key="login_redirect"):
            st.session_state.page = "login"
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)