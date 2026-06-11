"""Profile page — real user info and recent sessions."""
import streamlit as st
import requests
from components.shell import page_header
from utils.state import logout

BASE_URL = "http://127.0.0.1:5000"


def render() -> None:
    token = st.session_state.get("token")
    user_name = st.session_state.get("user_name", "Teacher")
    user_email = st.session_state.get("user_email", "")

    page_header(
        tag="Academic profile",
        tag_kind="gray",
        title=user_name,
        subtitle=f"<span class='msi' style='font-size:16px;vertical-align:-3px;'>mail</span> {user_email}",
    )

    av_col, form_col = st.columns([1, 3.5], gap="large")

    with av_col:
        st.markdown(
            """
            <div style="text-align:center;">
              <div style="width:110px;height:110px;border-radius:14px;background:#dbeafe;
                          margin:0 auto 8px;display:flex;align-items:center;
                          justify-content:center;font-size:3rem;border:2px solid #e8ecf5;">
                <span class='msi' style='font-size:22px;vertical-align:-3px;'>person</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with form_col:

        # -------------------------------
        # Basic info
        # -------------------------------
        with st.container(border=True):
            st.markdown(
                "<div style=\"font-family:'Sora',sans-serif;font-size:0.95rem;"
                "font-weight:700;color:#1a2340;margin-bottom:14px;\">"
                "<span class='msi' style='font-size:22px;vertical-align:-3px;'>person</span> Basic information</div>",
                unsafe_allow_html=True,
            )

            c1, c2 = st.columns(2)
            with c1:
                st.text_input("Username", value=user_name, key="_pf_name", disabled=True)
            with c2:
                st.text_input("Email", value=user_email, key="_pf_email", disabled=True)

            st.caption("Contact your administrator to update your profile information.")

        # -------------------------------
        # Recent sessions
        # -------------------------------
        with st.container(border=True):
            st.markdown(
                "<div style=\"font-family:'Sora',sans-serif;font-size:0.95rem;"
                "font-weight:700;color:#1a2340;margin-bottom:10px;\">"
                "<span class='msi' style='font-size:20px;vertical-align:-3px;'>bar_chart</span> Recent sessions</div>",
                unsafe_allow_html=True,
            )

            # Fetch real sessions
            try:
                res = requests.get(
                    f"{BASE_URL}/sessions",
                    headers={"Authorization": f"Bearer {token}"}
                )
                if res.status_code == 200:
                    sessions = res.json().get("sessions", [])

                    if not sessions:
                        st.info("No sessions yet. Upload a video to get started!")
                    else:
                        # Show last 3 sessions
                        for s in sessions[-3:]:
                            row_l, row_r = st.columns([3, 1])
                            row_l.markdown(f"**{s['video_name']}**")

                            if s["status"] == "done":
                                color = "#22c55e"
                            elif s["status"] == "processing":
                                color = "#f59e0b"
                            else:
                                color = "#ef4444"

                            row_r.markdown(
                                f"<div style='text-align:right;color:{color};"
                                f"font-weight:700;font-size:0.85rem;'>"
                                f"{s['status'].upper()}</div>",
                                unsafe_allow_html=True,
                            )
                            st.caption(f"Session #{s['session_id']} · {s['uploaded_at'][:10]}")
                            st.divider()
            except Exception:
                st.error("Could not load sessions.")

        # -------------------------------
        # Security
        # -------------------------------
        with st.container(border=True):
            st.markdown(
                "<div style=\"font-family:'Sora',sans-serif;font-size:0.95rem;"
                "font-weight:700;color:#1a2340;margin-bottom:4px;\">"
                "<span class='msi' style='font-size:20px;vertical-align:-3px;'>lock</span> Account security</div>"
                "<div style='font-size:0.82rem;color:#5a6480;line-height:1.5;"
                "margin-bottom:14px;'>"
                "Sign out to protect your account when you are done.</div>",
                unsafe_allow_html=True,
            )

            st.markdown('<div class="brand-btn">', unsafe_allow_html=True)
            if st.button("Sign out", use_container_width=False, key="_pf_signout"):
                logout()
            st.markdown('</div>', unsafe_allow_html=True)