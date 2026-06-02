# pages/settings.py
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
    <div class="settings-container fade-in">
        <div class="settings-header">
            <h1>Configuration Panel</h1>
            <p>System Settings - Adjust the StudentTion AI engine parameters</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Create tabs
    tab1, tab2, tab3 = st.tabs(["Analysis Engine", "Appearance", "Privacy & Data"])
    
    with tab1:
        st.markdown("""
        <div class="pro-tip">
            <strong>Pro Tip</strong><br>
            Lowering the detection threshold helps identify micro-distractions but may increase false positives in highly active classrooms.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<h3>Detection Threshold</h3>", unsafe_allow_html=True)
        threshold = st.slider("Sensitivity level for flagging 'Off-Task' behaviors", 0, 100, 74)
        st.caption(f"Current threshold: {threshold}%")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("Relaxed", use_container_width=True):
                st.success("Relaxed mode activated")
        with col2:
            if st.button("Standard", use_container_width=True):
                st.success("Standard mode activated")
        with col3:
            if st.button("Precise", use_container_width=True):
                st.success("Precise mode activated")
        
        st.divider()
        
        col1, col2 = st.columns(2)
        with col1:
            realtime = st.checkbox("Real-time Processing", value=True)
            st.caption("Update metrics every 200ms")
        with col2:
            anonymize = st.checkbox("Anonymize Video", value=True)
            st.caption("Apply blur to student faces")
    
    with tab2:
        st.markdown("""
        <div class="pro-tip">
            <strong>AI Suggestion</strong><br>
            "Optimize for right reading?" Our analysis suggests switching to Deep Night based on your current local time.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<h3>Theme Environment</h3>", unsafe_allow_html=True)
        st.caption("3 PRESETS AVAILABLE")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("Insight Blue\nDefault System", use_container_width=True):
                st.success("Insight Blue theme applied!")
        with col2:
            if st.button("Deep Night\nDark Mode", use_container_width=True):
                st.success("Deep Night theme applied!")
        with col3:
            if st.button("Eco Focus\nGreen Editorial", use_container_width=True):
                st.success("Eco Focus theme applied!")
        
        st.markdown("<h3>Accessibility & Type</h3>", unsafe_allow_html=True)
        
        font_scale = st.select_slider("Font Scale", options=["Small", "Standard", "Large", "Extra Large"], value="Standard")
        
        col1, col2 = st.columns(2)
        with col1:
            high_contrast = st.checkbox("High Contrast Mode")
            st.caption("Enhance UI clarity with sharper borders")
        with col2:
            motion_reduction = st.checkbox("Motion Reduction")
            st.caption("Simplify transitions and animations")
        
        dyslexic_font = st.checkbox("Dyslexic Friendly Font")
        
        st.info("Live Typography Preview: The quick brown fox jumps over the lazy dog. Studying is the bridge between the unknown and the known.")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Reset to Default", use_container_width=True):
                st.success("Settings reset to default!")
        with col2:
            if st.button("Save Appearance Changes", use_container_width=True):
                st.success("Appearance settings saved!")
    
    with tab3:
        st.markdown("""
        <div class="pro-tip">
            <strong>Did you know?</strong><br>
            Your data remains encrypted even during real-time processing. Our AI engine only interacts with anonymized vector data.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<h3>Data Retention</h3>", unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("Standard\n30 Days", use_container_width=True):
                st.success("Standard retention set")
        with col2:
            if st.button("Extended\n90 Days", use_container_width=True):
                st.success("Extended retention set")
        with col3:
            if st.button("Ephemeral\n24 Hours", use_container_width=True):
                st.success("Ephemeral retention set")
        
        st.caption("Anonymized insights are kept indefinitely for your longitudinal progress charts.")
        
        st.markdown("<h3>Security Controls</h3>", unsafe_allow_html=True)
        
        e2e_encryption = st.checkbox("End-to-End Processing", value=True)
        st.caption("Enables Zero-Knowledge processing for your uploads")
        
        st.markdown("<h3>GDPR & CCPA Compliance</h3>", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Request Archive", use_container_width=True):
                st.info("Archive request submitted")
        with col2:
            if st.button("Erase Account", use_container_width=True):
                st.warning("Account erasure requested")
    
    # Action buttons
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Discard Changes", use_container_width=True):
            st.info("Changes discarded")
    with col2:
        if st.button("Save Configuration", use_container_width=True):
            st.success("All settings saved successfully!")
    
    st.markdown('</div>', unsafe_allow_html=True)