"""Processing page — real status polling from Flask."""
import time
import streamlit as st
import requests
from components.shell import page_header

BASE_URL = "http://127.0.0.1:5000"


def render() -> None:
    page_header(
        tag="<span class='msi' style='font-size:20px;vertical-align:-3px;'>settings</span> Engine in motion",
        tag_kind="blue",
        title="Insight extraction in progress",
        subtitle=("Our neural models are scanning frame-by-frame to deliver "
                  "high-fidelity engagement metrics."),
    )

    session_id = st.session_state.get("current_session_id")
    token = st.session_state.get("token")

    # -------------------------------
    # Poll Flask /status endpoint
    # -------------------------------
    status = "processing"
    if session_id and token:
        try:
            response = requests.get(
                f"{BASE_URL}/status/{session_id}",
                headers={"Authorization": f"Bearer {token}"}
            )
            if response.status_code == 200:
                status = response.json().get("status", "processing")
        except Exception:
            st.error("Cannot connect to server. Is Flask running?")

    # -------------------------------
    # Map status to progress percentage
    # -------------------------------
    if status == "done":
        progress = 100
    elif status == "error":
        progress = 0
    else:
        # Slowly increase progress while processing
        current = st.session_state.get("analysis_progress", 0)
        progress = min(current + 5, 95)  # max 95% until done
        st.session_state.analysis_progress = progress

    main, side = st.columns([1.6, 1], gap="large")

    with main:
        st.markdown(
            """
            <style>
            @keyframes pulse {
              0%,100% { box-shadow: 0 8px 32px rgba(30,58,138,0.08); }
              50%     { box-shadow: 0 8px 48px rgba(30,58,138,0.22); }
            }
            </style>
            <div style="background:#fff;border-radius:20px;width:200px;height:200px;
                        margin:8px auto 24px;display:flex;align-items:center;
                        justify-content:center;font-size:4.5rem;
                        animation:pulse 2s ease-in-out infinite;"><span class='msi' style='font-size:22px;vertical-align:-3px;'>psychology</span></div>
            """,
            unsafe_allow_html=True,
        )

        c1, c2 = st.columns([3, 1])
        c1.markdown("**Total completion**")
        c2.markdown(
            f"<div style='text-align:right;font-family:Sora,sans-serif;"
            f"font-weight:800;color:#1e3a8a;'>{progress}%</div>",
            unsafe_allow_html=True,
        )
        st.progress(progress / 100)

        if status == "done":
            st.success("Processing complete!")
        elif status == "error":
            st.error("Processing failed! Please try again.")
        else:
            st.caption("Processing your video. Please wait...")

    with side:
        for ok, icon, title, sub in [
            (progress >= 30, "<span class='msi' style='font-size:22px;vertical-align:-3px;'>person</span>",
             "Detecting faces", "All unique students identified in view."),
            (progress >= 65, "<span class='msi' style='font-size:20px;vertical-align:-3px;'>bar_chart</span>",
             "Analyzing engagement", "Calculating focus variance and gaze."),
            (progress >= 100, "✨", "Generating summary", "Composing final report."),
        ]:
            bg      = "#f0fdff" if ok else "#fff"
            border  = "#0ea5e9" if ok else "#e8ecf5"
            opacity = 1.0 if ok else 0.55
            st.markdown(
                f"""
                <div style="background:{bg};border:1.5px solid {border};
                            border-radius:10px;padding:12px 14px;margin-bottom:10px;
                            display:flex;gap:12px;align-items:center;opacity:{opacity};">
                  <div style="width:36px;height:36px;border-radius:8px;background:#dbeafe;
                              display:flex;align-items:center;justify-content:center;
                              font-size:1rem;flex-shrink:0;">{icon}</div>
                  <div>
                    <div style="font-size:0.84rem;font-weight:700;color:#1a2340;">{title}</div>
                    <div style="font-size:0.74rem;color:#8a95b0;line-height:1.4;">{sub}</div>
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.divider()
    _, c2, _ = st.columns([1, 1, 4])
    with c2:
        st.markdown('<div class="ghost-btn">', unsafe_allow_html=True)
        if st.button("Cancel", use_container_width=True, key="_cancel_proc"):
            st.session_state.current_page = "upload"
            st.query_params["page"] = "upload"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    # -------------------------------
    # Auto redirect when done
    # -------------------------------
    if status == "done":
        st.session_state.analysis_progress = 100
        time.sleep(1)
        st.session_state.current_page = "extraction_done"
        st.query_params["page"] = "extraction_done"
        st.rerun()
    elif status == "processing":
        # Poll every 3 seconds
        time.sleep(3)
        st.rerun()