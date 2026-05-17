# pages/login.py
import streamlit as st
from utils.auth import login_user

def show():
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    
    left_col, right_col = st.columns([1, 1])
    
    with left_col:
        st.markdown("""
        <div class="login-left">
            <h1>🎓 StudenTion</h1>
            <h2>Attention into Insight.</h2>
            <p class="tagline">Experience the high-end editorial interface designed for focused academic excellence.</p>
            <div class="quote-text">
                <strong>DIGITAL LEARNING</strong><br>
                "The interface disappears to let the data take center stage."<br>
                — StudenTion AI Curator
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with right_col:
        st.markdown('<div class="login-right"><div class="login-header"><h2>Welcome Back</h2><p>Sign in to your intelligent learning environment.</p></div>', unsafe_allow_html=True)
        
        with st.form("login_form"):
            email = st.text_input("EMAIL ADDRESS", placeholder="name@university.edu")
            password = st.text_input("PASSWORD", type="password", placeholder="Password")
            st.checkbox("Keep me signed in")
            
            if st.form_submit_button("Sign In", use_container_width=True):
                if email and password:
                    user = login_user(email, password)
                    if user:
                        st.session_state.user = user
                        st.session_state.page = "dashboard"
                        st.rerun()
                    else:
                        st.markdown('<div class="alert-error">❌ Invalid credentials</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="alert-warning">⚠️ Please enter both email and password.</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="divider-text"><span>OR CONTINUE WITH</span></div>', unsafe_allow_html=True)
        
        if st.button("🌐 Sign in with Google", use_container_width=True):
            st.info("Google authentication coming soon!")
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        if st.button("Join the community", key="register_redirect"):
            st.session_state.page = "register"
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)