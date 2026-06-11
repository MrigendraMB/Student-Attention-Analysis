"""Home / landing page for authenticated users."""
import streamlit as st

from components.shell import sidebar_chrome


def render() -> None:
    pass  # sidebar rendered by app.py

    # ── Hero ────────────────────────────────────────────────────────────────
    left, right = st.columns([1.15, 1], gap="large")

    with left:
        st.markdown(
            """
            <span class="tag tag-teal"><span class='msi' style='font-size:14px;vertical-align:-2px;'></span> Next-gen education</span>
            <h1 class="display-xl">StudenTion</h1>
            <p class="section-sub" style="font-size:1.05rem;max-width:460px;">
              Attention into Insight - AI-powered student engagement
              analysis for the modern classroom.
            </p>
            """,
            unsafe_allow_html=True,
        )
        c1, c2, _ = st.columns([1, 1, 1.2])
        with c1:
            st.markdown('<div class="brand-btn">', unsafe_allow_html=True)
            if st.button("  Upload File", use_container_width=True, key="_home_up"):
                st.session_state.current_page = "upload"; st.query_params["page"] = "upload"; st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with c2:
            st.markdown('<div class="ghost-btn">', unsafe_allow_html=True)
            st.button("  Watch Demo", use_container_width=True, key="_home_demo")
            st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown(
            """
            <div class="hero-card">
              <div class="watermark">Student Engagement Analysis</div>
              <div class="hero-stat">
                <div class="icon-box"><span class='msi' style='font-size:22px;color:#5eead4;'>trending_up</span></div>
                <div>
                  <div class="label">Avg. attention</div>
                  <div class="value">84.2%</div>
                </div>
              </div>
              <div class="hero-insight">
                <div class="kicker">Real-time insight</div>
                <div class="body">
                  Engagement peaked during the 15-minute case-study section.
                </div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height:48px'></div>", unsafe_allow_html=True)

    # ── How it works ─────────────────────────────────────────────────────────
    st.markdown(
        """
        <h2 class="section-title">How it works</h2>
        <p class="section-sub">
          Seamlessly transform raw classroom data into actionable
          behavioral insights in three simple steps.
        </p>
        """,
        unsafe_allow_html=True,
    )

    steps = [
        ("cloud_upload", "",     "1. Upload",
         "Securely upload classroom images or video footage. Our platform supports all major educational media formats.",
         "Input layer"),
        ("psychology",   "teal", "2. Analyze",
         "Advanced AI models process facial cues, posture, and gaze to quantify engagement levels without compromising privacy.",
         "Processing layer"),
        ("insights",     "dark", "3. Results",
         "Receive detailed heatmaps and engagement timelines. Pinpoint exact moments where students thrived or lost focus.",
         "Output layer"),
    ]
    cols = st.columns(3, gap="medium")
    for col, (icon, mod, title, body, tag) in zip(cols, steps):
        card_cls = "hiw-card dark" if mod == "dark" else "hiw-card"
        icon_cls = f"hiw-icon {mod}" if mod else "hiw-icon"
        col.markdown(
            f"""
            <div class="{card_cls}">
              <div class="{icon_cls}"><span class='msi' style='font-size:22px;'>{icon}</span></div>
              <div class="hiw-title">{title}</div>
              <div class="hiw-body">{body}</div>
              <div class="hiw-divider"></div>
              <div class="hiw-tag">{tag}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
