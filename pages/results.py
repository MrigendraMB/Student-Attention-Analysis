# pages/results.py
import streamlit as st
import pandas as pd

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
    st.markdown('<div class="results-container fade-in">', unsafe_allow_html=True)
    
    # Header
    st.markdown("""
    <div class="results-header">
        <h1>Lecture Analysis: Advanced Physics</h1>
        <p>Visual insights extracted from Session ID #SP-2024-081. Analyzing engagement patterns across 24 identified subjects.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Visual Field Mapping
    st.markdown("""
    <div class="visual-field">
        <h3>VISUAL FIELD MAPPING</h3>
        <div class="engagement-grid">
            <div class="engagement-bar">
                <div class="bar" style="height: 80px;"></div>
                <div class="bar-label">ATTENTIVE</div>
                <div class="percentage">80%</div>
            </div>
            <div class="engagement-bar">
                <div class="bar" style="height: 60px;"></div>
                <div class="bar-label">DISTRACTED</div>
                <div class="percentage">60%</div>
            </div>
            <div class="engagement-bar">
                <div class="bar" style="height: 40px;"></div>
                <div class="bar-label">NOT ATTENTIVE</div>
                <div class="percentage">40%</div>
            </div>
            <div class="engagement-bar">
                <div class="bar" style="height: 20px;"></div>
                <div class="bar-label">DISTRACTED</div>
                <div class="percentage">20%</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Stats Grid
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="stat-card">
            <h4>ENGAGEMENT INSIGHT</h4>
            <p>Most students were attentive during this session.<br>
            Peak engagement correlated with the visual demonstration segment between 12:00 and 18:00.</p>
            <div style="margin-top: 1rem;">
                <div><strong>Total Detected:</strong> 24</div>
                <div><strong>Engagement:</strong> 82%</div>
                <div><strong>Attentive:</strong> 75%</div>
                <div><strong>Distracted:</strong> 25%</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="stat-card">
            <h4>OVERALL COMPOSITION</h4>
            <div style="text-align: center;">
                <div class="value" style="font-size: 3rem;">75%</div>
                <div>ENGAGED</div>
                <div style="margin-top: 1rem;">
                    <div><strong>Attentive Students:</strong> 18</div>
                    <div><strong>Distracted Students:</strong> 06</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Timeline
    st.markdown("""
    <div class="timeline-container">
        <h3>SESSION TIMELINE ENGAGEMENT</h3>
        <div class="timeline-bar"></div>
        <div class="timeline-labels">
            <span>00:00</span>
            <span>16:00</span>
            <span>30:00</span>
            <span>45:00</span>
            <span>00:00</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Data Table
    st.markdown("<h3>INDIVIDUAL SUBJECT DATA</h3>", unsafe_allow_html=True)
    
    data = {
        "STUDENT ID": ["STD-001", "STD-014", "STD-009"],
        "CURRENT STATUS": ["Attentive", "Distracted", "Attentive"],
        "CONFIDENCE SCORE": ["98%", "92%", "87%"],
        "AVG. DWELL TIME": ["42m 12s", "12m 45s", "38m 04s"]
    }
    
    df = pd.DataFrame(data)
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    # Back button
    if st.button("Back to Dashboard", use_container_width=False):
        st.session_state.page = "dashboard"
        st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)