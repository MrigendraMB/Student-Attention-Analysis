"""Results page — engagement metrics, charts, and per-student table."""
import pandas as pd
import streamlit as st
import requests
from components.shell import page_header

BASE_URL = "http://127.0.0.1:5000"


def render() -> None:
    session_id = st.session_state.get("current_session_id")
    token = st.session_state.get("token")

    # -------------------------------
    # Fetch results from Flask
    # -------------------------------
    results = []
    timeline_data = {}

    if session_id and token:
        try:
            # Get summary results
            res = requests.get(
                f"{BASE_URL}/results/{session_id}",
                headers={"Authorization": f"Bearer {token}"}
            )
            if res.status_code == 200:
                results = res.json().get("results", [])

            # Get timeline data
            tl = requests.get(
                f"{BASE_URL}/timeline/{session_id}",
                headers={"Authorization": f"Bearer {token}"}
            )
            if tl.status_code == 200:
                timeline_data = tl.json().get("timeline", {})

        except Exception:
            st.error("Cannot connect to server. Is Flask running?")

    # -------------------------------
    # Calculate stats from results
    # -------------------------------
    total_students = len(results)
    avg_attention = round(
        sum(float(r["attentive_percent"]) for r in results) / total_students, 1
    ) if total_students > 0 else 0.0

    attentive_count = sum(
        1 for r in results if float(r["attentive_percent"]) >= 50
    )
    distracted_count = total_students - attentive_count

    # -------------------------------
    # Header with export buttons
    # -------------------------------
    hdr_l, hdr_r = st.columns([3, 1.2])
    with hdr_l:
        page_header(
            tag="AI analysis complete",
            tag_kind="green",
            title=f"Lecture analysis · Session #{session_id}",
            subtitle=(
                f"Visual insights extracted from session #{session_id} — "
                f"engagement patterns across {total_students} identified subjects."
            ),
        )
    with hdr_r:
        st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
        b1, b2 = st.columns(2)
        with b1:
            st.markdown('<div class="ghost-btn">', unsafe_allow_html=True)
            # Fetch CSV and download
            if st.button("Export CSV", use_container_width=True, key="_res_csv"):
                try:
                    csv_res = requests.get(
                        f"{BASE_URL}/download/summary/{session_id}",
                        headers={"Authorization": f"Bearer {token}"}
                    )
                    if csv_res.status_code == 200:
                        st.download_button(
                            label="Download CSV",
                            data=csv_res.content,
                            file_name=f"summary_{session_id}.csv",
                            mime="text/csv",
                            key="_download_csv"
                        )
                except Exception:
                    st.error("Could not download CSV!")
            st.markdown('</div>', unsafe_allow_html=True)
        with b2:
            st.markdown('<div class="brand-btn">', unsafe_allow_html=True)
            if st.button("⬇ Frame Data", use_container_width=True, key="_res_frame"):
                try:
                    frame_res = requests.get(
                        f"{BASE_URL}/download/framedata/{session_id}",
                        headers={"Authorization": f"Bearer {token}"}
                    )
                    if frame_res.status_code == 200:
                        st.download_button(
                            label="Download Frame Data",
                            data=frame_res.content,
                            file_name=f"framedata_{session_id}.csv",
                            mime="text/csv",
                            key="_download_frame"
                        )
                except Exception:
                    st.error("Could not download frame data!")
            st.markdown('</div>', unsafe_allow_html=True)

    # -------------------------------
    # Visual field + insight panel
    # -------------------------------
    vid_col, ins_col = st.columns([1.6, 1], gap="medium")

    with vid_col:
        try:
            video_res = requests.get(
                f"{BASE_URL}/video/{session_id}",
                headers={"Authorization": f"Bearer {token}"}
            )
            if video_res.status_code == 200:
                st.video(video_res.content)

                st.download_button(
                    label="⬇ Download Video",
                    data=video_res.content,
                    file_name=f"session_{session_id}_output.mp4",
                    mime="video/mp4",
                    use_container_width=True,
                    key="_download_video"
                )
            else:
                st.info("Video not available yet.")
        except Exception:
            st.error("Could not load video.")

    with ins_col:
    # keep your existing insight panel here
        st.markdown("<br>", unsafe_allow_html=True)

    # -------------------------------
    # Session timeline chart
    # -------------------------------
    st.markdown("##### Session timeline engagement")

    if timeline_data:
        attention_map = {"Attentive": 100, "Partial": 50, "Inattentive": 0}

        rows = []
        for student, frames in timeline_data.items():
            for row in frames:
                rows.append({
                    "Frame": row["frame"],
                    "Student": student,
                    "Attention Score": attention_map.get(row["attention"], 0),
                    "Status": row["attention"]
                })

        if rows:
            df_timeline = pd.DataFrame(rows)

            # Pivot so each student is a column
            pivot = df_timeline.pivot_table(
                index="Frame",
                columns="Student",
                values="Attention Score",
                aggfunc="mean"
            ).fillna(0)

            st.line_chart(pivot, height=250)

            # Add legend
            st.caption("📊 Score: 100 = Attentive · 50 = Partial · 0 = Inattentive")
    else:
        st.info("No timeline data available.")

    # -------------------------------
    # Per-student table
    # -------------------------------
    st.markdown("##### Individual subject data")

    if results:
        df = pd.DataFrame([
            {
                "Student":        r["student"],
                "Attentive %":    float(r["attentive_percent"]),
                "Partial %":      float(r["partial_percent"]),
                "Inattentive %":  float(r["inattentive_percent"]),
                "Status":         (
                    "Attentive" if float(r["attentive_percent"]) >= 65
                    else "Partial" if float(r["attentive_percent"]) >= 35
                    else "Inattentive"
                )
            }
            for r in results
        ])

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Attentive %": st.column_config.ProgressColumn(
                    "Attentive %", format="%.1f%%", min_value=0, max_value=100,
                ),
                "Partial %": st.column_config.ProgressColumn(
                    "Partial %", format="%.1f%%", min_value=0, max_value=100,
                ),
                "Inattentive %": st.column_config.ProgressColumn(
                    "Inattentive %", format="%.1f%%", min_value=0, max_value=100,
                ),
                "Status": st.column_config.TextColumn("Status"),
            },
        )
    else:
        st.info("No results available.")