# pages/dashboard.py
import streamlit as st

def show():
    # Sidebar
    with st.sidebar:
        st.markdown(f"""
        <div class="custom-sidebar">
            <div style="text-align:left; padding:0 1rem;">
                <div style="font-size:2rem;">🎓</div>
                <h3 style="margin:0.5rem 0;">StudentTion</h3>
                <p style="color:#999; font-size:0.7rem;">ATTENTION INTO INSIGHT</p>
                <hr class="custom-divider">
                <p>👤 Welcome, <strong>{st.session_state.user}</strong></p>
            </div>
        """, unsafe_allow_html=True)
        
        # Navigation
        for label, page in [("🏠 Home", "dashboard"), ("📤 Upload", "upload"), ("📊 Results", "results"), ("📈 Reports", "reports")]:
            if st.button(label, use_container_width=True):
                st.session_state.page = page
                st.rerun()
        
        st.markdown("<hr class='custom-divider'>", unsafe_allow_html=True)
        
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.user = None
            st.session_state.page = "login"
            st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Main content
    st.markdown("""
    <div class="dashboard-header">
        <h1>NEXT-GEN EDUCATION</h1>
        <h2>StudentTion</h2>
        <p>Attention into insight — AI-powered student engagement analysis for the modern classroom.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1,1,1])
    with col2:
        c1, c2 = st.columns(2)
        with c1:
            if st.button("📤 Upload File", use_container_width=True):
                st.session_state.page = "upload"
                st.rerun()
        with c2:
            st.button("▶️ Watch Demo", use_container_width=True)
    
    # Metrics
    for col, (value, label) in zip(st.columns(3), [("84.2%", "Avg Attention"), ("15 min", "Peak Engagement"), ("High", "Focus Score")]):
        col.markdown(f'<div class="metric-card"><h3>{value}</h3><p>{label}</p></div>', unsafe_allow_html=True)
    
    st.markdown("<hr class='custom-divider'>", unsafe_allow_html=True)
    st.markdown('<div class="how-it-works"><h2>How it works</h2><p>Seamlessly transform raw classroom data into actionable behavioral insights in three simple steps.</p></div>', unsafe_allow_html=True)
    
    # Steps
    steps = [("1", "Upload", "Securely upload classroom images or video footage.", "INPUT LAYER"),
             ("2", "Analyze", "Advanced AI models process facial cues, posture, and gaze.", "PROCESSED LAYER"),
             ("3", "Results", "Receive detailed heatmaps and engagement timelines.", "OUTPUT LAYER")]
    
    for col, (num, title, desc, tag) in zip(st.columns(3), steps):
        col.markdown(f'<div class="step-card"><div class="step-number">{num}</div><h3>{title}</h3><p>{desc}</p><p class="step-tag">{tag}</p></div>', unsafe_allow_html=True)