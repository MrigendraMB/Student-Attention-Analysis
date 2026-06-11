"""Settings page — analysis engine parameters."""
import streamlit as st
from components.shell import page_header


def render() -> None:
    page_header(
        tag="Configuration panel",
        tag_kind="gray",
        title="System settings",
        subtitle=("Adjust the StudenTion AI engine parameters to fine-tune "
                  "attention detection sensitivity."),
    )

    nav_col, content_col = st.columns([1, 3], gap="large")

    with nav_col:
        section = st.radio(
            "Settings sections",
            ["Analysis engine", "Privacy & data"],
            label_visibility="collapsed",
            key="_settings_section",
        )
        with st.container(border=True):
            st.markdown(
                """
                <div style="background:#1e3a8a;border-radius:10px;padding:14px;color:#fff;
                            margin:-12px;">
                  <div style="font-size:0.64rem;font-weight:700;text-transform:uppercase;
                              letter-spacing:0.09em;color:rgba(255,255,255,0.55);
                              margin-bottom:6px;">💡 Pro tip</div>
                  <div style="font-size:0.8rem;color:rgba(255,255,255,0.85);line-height:1.55;">
                    Lowering the detection threshold helps identify micro-distractions
                    but may increase false positives in highly active classrooms.
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with content_col:
        if section.startswith("⚙️"):
            _engine_section()
        else:
            _privacy_section()

    st.divider()
    _, c1, c2 = st.columns([4, 1, 1])
    with c1:
        st.markdown('<div class="ghost-btn">', unsafe_allow_html=True)
        if st.button("Discard", use_container_width=True, key="_discard"):
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="brand-btn">', unsafe_allow_html=True)
        if st.button("Save", use_container_width=True, key="_save"):
            st.toast("Settings saved", icon="✅")
        st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
def _engine_section() -> None:
    with st.container(border=True):
        st.markdown("##### Analysis engine")

        # Detection threshold — connected to session state
        # This affects how strictly attention is classified
        st.session_state.detection_threshold = st.slider(
            "Detection threshold",
            min_value=0, max_value=100,
            value=int(st.session_state.get("detection_threshold", 74)),
            help="Sensitivity level for flagging off-task behaviors.",
        )

        st.markdown(
            """
            <div style="font-size:0.82rem;color:#5a6480;line-height:1.55;margin-top:8px;">
            <b>Low (0–40)</b> → Stricter. More students flagged as inattentive.<br>
            <b>Medium (40–70)</b> → Balanced detection.<br>
            <b>High (70–100)</b> → Lenient. Only very distracted students flagged.
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.divider()

        # Max students to detect
        st.number_input(
            "Maximum students to detect",
            min_value=1,
            max_value=20,
            value=st.session_state.get("max_students", 7),
            help="Maximum number of faces to detect per frame.",
            key="max_students"
        )


# ─────────────────────────────────────────────────────────────────────────────
def _privacy_section() -> None:
    with st.container(border=True):
        st.markdown("##### Privacy & data")

        st.checkbox(
            "Auto-delete uploaded video after analysis",
            value=False,
            key="_auto_delete",
            help="Removes the original uploaded video once processing is complete."
        )

        st.checkbox(
            "Save frame data to database",
            value=True,
            key="_save_frames",
            help="Stores per-frame yaw, pitch and attention data. Disable to save storage."
        )

        st.divider()
        st.caption(
            "All data is stored locally on your server. "
            "No data is shared with third parties."
        )