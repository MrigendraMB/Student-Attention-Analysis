"""Extraction-complete confirmation page."""
import streamlit as st
import requests
from components.shell import sidebar_chrome

BASE_URL = "http://127.0.0.1:5000"


def render() -> None:
    pass  # sidebar rendered by app.py

    # -------------------------------
    # Fetch real results from Flask
    # -------------------------------
    session_id = st.session_state.get("current_session_id")
    token = st.session_state.get("token")

    subjects_detected = 0
    avg_attention = 0.0

    if session_id and token:
        try:
            response = requests.get(
                f"{BASE_URL}/results/{session_id}",
                headers={"Authorization": f"Bearer {token}"}
            )
            if response.status_code == 200:
                data = response.json()
                results = data.get("results", [])

                # Number of students detected
                subjects_detected = len(results)

                # Average attention across all students
                if subjects_detected > 0:
                    avg_attention = sum(
                        float(r["attentive_percent"]) for r in results
                    ) / subjects_detected

        except Exception:
            st.error("Cannot connect to server. Is Flask running?")

    st.markdown("<div style='height:32px'></div>", unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 2, 1])
    with mid:
        st.markdown(
            """
            <div style="text-align:center;">
              <div style="width:96px;height:96px;border-radius:50%;background:#dcfce7;
                          display:flex;align-items:center;justify-content:center;
                          font-size:2.6rem;margin:0 auto 20px;"><span class='msi' style='font-size:22px;vertical-align:-3px;'>check_circle</span></div>
              <div style="font-family:'Sora',sans-serif;font-size:2rem;font-weight:800;
                          color:#1a2340;margin-bottom:8px;">
                Extraction complete
              </div>
              <p style="color:#5a6480;font-size:0.95rem;line-height:1.65;max-width:480px;
                        margin:0 auto 28px;">
                Your session has been fully processed. Engagement metrics, gaze
                heatmaps and per-student timelines are ready to explore.
              </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # -------------------------------
        # Show real stats
        # -------------------------------
        with st.container(border=True):
            cols = st.columns(3)
            for col, (label, value) in zip(cols, [
                ("Session ID",        f"#{session_id}"),
                ("Subjects detected", str(subjects_detected)),
                ("Avg. attention",    f"{round(avg_attention, 1)}%"),
            ]):
                col.markdown(
                    f"""
                    <div style="text-align:center;padding:4px;">
                      <div style="font-size:0.68rem;font-weight:700;text-transform:uppercase;
                                  letter-spacing:0.08em;color:#8a95b0;margin-bottom:4px;">
                        {label}
                      </div>
                      <div style="font-family:'Sora',sans-serif;font-size:1.5rem;
                                  font-weight:800;color:#1a2340;">{value}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            st.markdown('<div class="brand-btn">', unsafe_allow_html=True)
            if st.button("View results  →", use_container_width=True, key="_view_results"):
                st.session_state.current_page = "results"
                st.query_params["page"] = "results"
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with c2:
            st.markdown('<div class="ghost-btn">', unsafe_allow_html=True)
            if st.button("Upload another session", use_container_width=True, key="_up_again"):
                st.session_state.analysis_progress = 0
                st.session_state.uploaded_files = []
                st.session_state.current_session_id = None
                st.session_state.current_page = "upload"
                st.query_params["page"] = "upload"
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)