# pages/reports.py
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
    <div class="reports-container fade-in">
        <div class="reports-header">
            <h1>Analysis Reports</h1>
            <p>Access your historical engagement data and behavioral insights from previous lecture sessions.</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Engagement Summary
    st.markdown("""
    <div class="engagement-summary">
        <h3>AVERAGE ENGAGEMENT</h3>
        <div class="big-number">84.2%</div>
        <small>Across all sessions</small>
    </div>
    """, unsafe_allow_html=True)
    
    # Reports List
    reports_data = [
        {
            "name": "Psychology_101_Lecture_04.mp4",
            "size": "423 MB",
            "duration": "58 mins",
            "date": "Oct 24, 2024",
            "engagement": "88%",
            "summary": "High participation in Q&A session",
            "status": "high"
        },
        {
            "name": "Neuroscience_Seminar_B.mp4",
            "size": "1.2 GB",
            "duration": "120 mins",
            "date": "Oct 21, 2024",
            "engagement": "72%",
            "summary": "Larger lecture at 45-minute mark",
            "status": "medium"
        },
        {
            "name": "Ethics_Workshop_Group_C.mp4",
            "size": "890 MB",
            "duration": "45 mins",
            "date": "Oct 18, 2024",
            "engagement": "94%",
            "summary": "Exciting focus throughout session",
            "status": "high"
        },
        {
            "name": "Intro_to_Sociology_Lec_12.mp4",
            "size": "210 MB",
            "duration": "30 mins",
            "date": "Oct 15, 2024",
            "engagement": "65%",
            "summary": "Lower than average engagement",
            "status": "low"
        }
    ]
    
    for idx, report in enumerate(reports_data):
        status_class = f"engagement-{report['status']}"
        
        # Gradient for the report card
        if report['status'] == 'high':
            gradient = "linear-gradient(135deg, #ffffff 0%, #E8F5E9 100%)"
        elif report['status'] == 'medium':
            gradient = "linear-gradient(135deg, #ffffff 0%, #FFF3E0 100%)"
        else:
            gradient = "linear-gradient(135deg, #ffffff 0%, #FFEBEE 100%)"
        
        with st.container():
            st.markdown(f"""
            <div style="background: {gradient}; border-radius: 12px; padding: 1.5rem; margin-bottom: 1rem; border: 1px solid #eaeaea;">
                <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 1rem;">
                    <div>
                        <div style="font-size: 1.1rem; font-weight: 600; color: #1E3A8A;">{report['name']}</div>
                        <div style="font-size: 0.75rem; color: #999;">{report['size']} • {report['duration']} • {report['date']}</div>
                    </div>
                    <div>
                        <span class="engagement-badge {status_class}" style="font-size: 0.9rem; padding: 0.35rem 1rem;">{report['engagement']}</span>
                    </div>
                </div>
                <div style="color: #666; font-size: 0.85rem; margin-bottom: 1rem; padding-bottom: 1rem; border-bottom: 1px solid #eaeaea;">
                    {report['summary']}
                </div>
                <div style="display: flex; gap: 1rem; justify-content: flex-end;">
            """, unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("View Insights", key=f"view_{idx}", use_container_width=True):
                    st.session_state.page = "results"
                    st.rerun()
            with col2:
                if st.button("Download", key=f"download_{idx}", use_container_width=True):
                    st.info("Download feature coming soon!")
            
            st.markdown("</div></div>", unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)