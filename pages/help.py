# pages/help.py
import streamlit as st

def show():
    with st.sidebar:
        st.markdown(f"""
        <div class="custom-sidebar">
            <div style="text-align:left; padding:0 1rem;">
                <div style="font-size:2rem; margin-bottom: 0.5rem;">🎓</div>
                <h3 style="margin:0.5rem 0; color: #1E3A8A;">StudentTion</h3>
                <p style="color:#999; font-size:0.7rem; letter-spacing: 1px;">ATTENTION INTO INSIGHT</p>
                <hr class="custom-divider">
                <p style="color: #666; font-size: 0.85rem;">Welcome, <strong style="color: #1E3A8A;">{st.session_state.user}</strong></p>
            </div>
        """, unsafe_allow_html=True)
        
        # Navigation - No emojis
        nav_items = [
            ("Home", "dashboard"),
            ("Upload", "upload"),
            ("Results", "results"),
            ("Reports", "reports"),
            ("Settings", "settings"),
            ("Help", "help")
        ]
        
        for label, page in nav_items:
            if st.session_state.page == page:
                st.markdown('<div class="nav-active">', unsafe_allow_html=True)
                if st.button(f"• {label}", use_container_width=True, key=f"nav_{label}"):
                    st.session_state.page = page
                    st.rerun()
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                if st.button(label, use_container_width=True, key=f"nav_{label}"):
                    st.session_state.page = page
                    st.rerun()
        
        st.markdown("<hr class='custom-divider'>", unsafe_allow_html=True)
        
        if st.button("Logout", use_container_width=True):
            st.session_state.user = None
            st.session_state.page = "login"
            st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Main content
    st.markdown("""
    <div class="help-container fade-in">
        <div class="help-header">
            <h1>How can we help?</h1>
            <p>Search for articles, guides, or troubleshooting...</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Search section
    search_query = st.text_input("", placeholder="Search for articles, guides, or troubleshooting...", key="help_search")
    
    # Popular topics
    st.markdown("""
    <div class="popular-topics">
        <span class="topic-tag">Popular: API Setup</span>
        <span class="topic-tag">Password Reset</span>
        <span class="topic-tag">Exporting Data</span>
    </div>
    """, unsafe_allow_html=True)
    
    # Help Categories Grid
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="help-category">
            <h3>Getting Started</h3>
            <ul class="help-list">
                <li><a href="#">Quick Start Guide</a></li>
                <li><a href="#">Importing Materials</a></li>
                <li><a href="#">System Requirements</a></li>
                <li><a href="#">UI Overview</a></li>
            </ul>
        </div>
        
        <div class="help-category">
            <h3>Data Privacy</h3>
            <ul class="help-list">
                <li><a href="#">GDPR Compliance</a></li>
                <li><a href="#">Data Encryption</a></li>
                <li><a href="#">Opt-out Settings</a></li>
                <li><a href="#">Privacy Report</a></li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="help-category">
            <h3>Analysis Troubleshooting</h3>
            <ul class="help-list">
                <li><a href="#">Processing Delays</a></li>
                <li><a href="#">Incorrect Citations</a></li>
                <li><a href="#">File Format Errors</a></li>
                <li><a href="#">AI Hallucination Fixes</a></li>
            </ul>
        </div>
        
        <div class="help-category">
            <h3>Account Management</h3>
            <ul class="help-list">
                <li><a href="#">Billing & Subscriptions</a></li>
                <li><a href="#">Changing Passwords</a></li>
                <li><a href="#">Team Permissions</a></li>
                <li><a href="#">Closing Account</a></li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Support Section
    st.markdown("""
    <div class="support-section">
        <h3>Still need help?</h3>
        <p>Our expert support team is available 24/7 to help you get the most out of StudenTion.</p>
        <div style="display: flex; gap: 1rem; justify-content: center; margin-top: 1rem;">
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Live Chat Support", use_container_width=True):
            st.info("Connecting to support chat...")
    with col2:
        if st.button("Contact via Email", use_container_width=True):
            st.info("Opening email client...")
    
    st.markdown("""
        </div>
    </div>
    </div>
    """, unsafe_allow_html=True)