# pages/dashboard.py
import streamlit as st

def show():
    # Sidebar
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
            # Highlight active page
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
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    
    # Dashboard Header with Gradient Background
    st.markdown("""
    <div style="background: linear-gradient(135deg, #1E3A8A 0%, #3B82F6 100%); border-radius: 16px; padding: 2.5rem; text-align: center; margin-bottom: 2rem; color: white;">
        <h1 style="font-size: 0.8rem; letter-spacing: 2px; margin-bottom: 1rem; opacity: 0.9;">NEXT-GEN EDUCATION</h1>
        <h2 style="font-size: 3rem; margin: 0.5rem 0; font-weight: 700;">StudentTion</h2>
        <p style="font-size: 1rem; margin-top: 1rem; opacity: 0.95;">Attention into insight — AI-powered student engagement analysis for the modern classroom.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Action Buttons
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("Upload File", use_container_width=True, key="upload_btn"):
                st.session_state.page = "upload"
                st.rerun()
        with col_b:
            if st.button("Watch Demo", use_container_width=True, key="demo_btn"):
                st.info("Demo video coming soon!")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Metrics Row
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>84.2%</h3>
            <p>Avg Attention</p>
            <small style="color: #2E7D32;">↑ 5.2% from last session</small>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>15 min</h3>
            <p>Peak Engagement</p>
            <small style="color: #666;">During interactive segment</small>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>High</h3>
            <p>Focus Score</p>
            <small style="color: #2E7D32;">Above average</small>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<hr class='custom-divider'>", unsafe_allow_html=True)
    
    # How it works section
    st.markdown("""
    <div class="how-it-works">
        <h2>How it works</h2>
        <p>Seamlessly transform raw classroom data into actionable behavioral insights in three simple steps.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Steps
    col1, col2, col3 = st.columns(3)
    
    steps = [
        ("1", "Upload", "Securely upload classroom images or video footage. Our platform supports all major educational media formats.", "INPUT LAYER"),
        ("2", "Analyze", "Advanced AI models process facial cues, posture, and gaze to quantify engagement levels without compromising privacy.", "PROCESSED LAYER"),
        ("3", "Results", "Receive detailed heatmaps and engagement timelines. Project exact moments where students thrived or lost focus.", "OUTPUT LAYER")
    ]
    
    for col, (num, title, desc, tag) in zip([col1, col2, col3], steps):
        with col:
            st.markdown(f"""
            <div class="step-card">
                <div class="step-number">{num}</div>
                <h3>{title}</h3>
                <p>{desc}</p>
                <p class="step-tag">{tag}</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Recent Activity Section
    st.markdown("""
    <div class="how-it-works">
        <h2>Recent Activity</h2>
        <p>Your latest analyzed sessions</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Recent activities with gradient backgrounds
    recent_data = [
        {"session": "Advanced Physics - Lecture 4", "date": "Today, 2:30 PM", "engagement": "88%", "status": "high"},
        {"session": "Neuroscience Seminar B", "date": "Yesterday", "engagement": "72%", "status": "medium"},
        {"session": "Ethics Workshop Group C", "date": "Oct 24, 2024", "engagement": "94%", "status": "high"},
        {"session": "Intro to Sociology - Lec 12", "date": "Oct 22, 2024", "engagement": "65%", "status": "low"}
    ]
    
    for idx, session in enumerate(recent_data):
        status_class = f"engagement-{session['status']}"
        
        # Gradient background based on engagement
        if session['status'] == 'high':
            gradient = "linear-gradient(135deg, #E8F5E9 0%, #C8E6C9 100%)"
        elif session['status'] == 'medium':
            gradient = "linear-gradient(135deg, #FFF3E0 0%, #FFE0B2 100%)"
        else:
            gradient = "linear-gradient(135deg, #FFEBEE 0%, #FFCDD2 100%)"
        
        st.markdown(f"""
        <div style="background: {gradient}; border-radius: 12px; padding: 1rem; margin-bottom: 0.75rem; border: 1px solid rgba(0,0,0,0.05);">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div style="flex: 2;">
                    <div style="font-weight: 600; color: #1E3A8A;">{session['session']}</div>
                    <div style="font-size: 0.75rem; color: #666;">{session['date']}</div>
                </div>
                <div style="flex: 1; text-align: center;">
                    <span class="engagement-badge {status_class}" style="font-size: 0.85rem; font-weight: 600;">{session['engagement']}</span>
                </div>
                <div>
        """, unsafe_allow_html=True)
        
        if st.button("View", key=f"view_recent_{idx}"):
            st.session_state.page = "results"
            st.rerun()
        
        st.markdown("</div></div></div>", unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)