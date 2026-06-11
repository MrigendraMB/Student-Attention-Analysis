"""Historical reports list — connected to Flask backend."""
import pandas as pd
import streamlit as st
import requests
from components.shell import page_header

BASE_URL = "http://127.0.0.1:5000"


def render() -> None:
    token = st.session_state.get("token")

    # -------------------------------
    # Fetch all sessions from Flask
    # -------------------------------
    sessions = []
    if token:
        try:
            res = requests.get(
                f"{BASE_URL}/sessions",
                headers={"Authorization": f"Bearer {token}"}
            )
            if res.status_code == 200:
                sessions = res.json().get("sessions", [])
        except Exception:
            st.error("Cannot connect to server. Is Flask running?")

    # -------------------------------
    # Fetch avg attention per session
    # -------------------------------
    rows = []
    total_avg = 0.0

    for s in sessions:
        if s["status"] != "done":
            continue

        avg_attention = 0.0
        try:
            res = requests.get(
                f"{BASE_URL}/results/{s['session_id']}",
                headers={"Authorization": f"Bearer {token}"}
            )
            if res.status_code == 200:
                results = res.json().get("results", [])
                if results:
                    avg_attention = round(
                        sum(float(r["attentive_percent"]) for r in results) / len(results), 1
                    )
        except Exception:
            pass

        rows.append({
            "session_id":   s["session_id"],
            "File":         s["video_name"],
            "Date":         s["uploaded_at"][:10],
            "Students":     len(results) if results else 0,
            "Attention":    avg_attention,
            "Status":       s["status"],
        })

    # Overall average attention
    if rows:
        total_avg = round(
            sum(r["Attention"] for r in rows) / len(rows), 1
        )

    # -------------------------------
    # Header
    # -------------------------------
    hdr_l, hdr_r = st.columns([3, 1])
    with hdr_l:
        page_header(
            tag="<span class='msi' style='font-size:20px;vertical-align:-3px;'>folder</span> History",
            tag_kind="gray",
            title="Analysis reports",
            subtitle=("Access historical engagement data and behavioral insights "
                      "from previous lecture sessions."),
        )
    with hdr_r:
        st.markdown(
            f"""
            <div style="background:#e0f7fa;border:1.5px solid #b2ebf2;border-radius:12px;
                        padding:16px 20px;">
              <div style="font-size:0.62rem;font-weight:700;text-transform:uppercase;
                          letter-spacing:0.09em;color:#0ea5e9;margin-bottom:4px;">
                <span class='msi' style='font-size:20px;vertical-align:-3px;'>trending_up</span> Average engagement</div>
              <div style="font-family:'Sora',sans-serif;font-size:1.8rem;font-weight:800;
                          color:#1a2340;">{total_avg}%</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # -------------------------------
    # Show sessions table
    # -------------------------------
    if not rows:
        st.info("No completed sessions yet. Upload a video to get started!")
        return

    df = pd.DataFrame(rows)

    st.dataframe(
        df.drop(columns=["session_id"]),
        use_container_width=True,
        hide_index=True,
        column_config={
            "File":      st.column_config.TextColumn("File", width="large"),
            "Date":      st.column_config.TextColumn("Date", width="small"),
            "Students":  st.column_config.NumberColumn("Students", width="small"),
            "Attention": st.column_config.ProgressColumn(
                "Avg Attention", format="%.1f%%", min_value=0, max_value=100,
            ),
            "Status":    st.column_config.TextColumn("Status", width="small"),
        },
        height=320,
    )

    # -------------------------------
    # View a previous session
    # -------------------------------
    st.markdown("##### View a previous session")

    session_options = {
        f"Session #{r['session_id']} - {r['File']} ({r['Date']})": r["session_id"]
        for r in rows
    }

    selected = st.selectbox(
        "Select session",
        options=list(session_options.keys()),
        label_visibility="collapsed"
    )

    st.markdown('<div class="brand-btn">', unsafe_allow_html=True)
    if st.button("View results →", use_container_width=False, key="_view_old_session"):
        st.session_state.current_session_id = session_options[selected]
        st.session_state.current_page = "results"
        st.query_params["page"] = "results"
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)