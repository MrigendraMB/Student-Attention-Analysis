import streamlit as st
from components.shell import page_header
import requests

def render() -> None:
    page_header(
        tag=" Data ingestion",
        tag_kind="teal",
        title="Upload study session",
        subtitle=("Select your session recordings or class images. Our AI engine "
                  "will analyze gaze patterns, cognitive load and engagement."),
    )

    # Initialize your session state tracking queue if it doesn't exist
    if "uploaded_files" not in st.session_state:
        st.session_state.uploaded_files = []

    left, right = st.columns([2.2, 1], gap="large")

    with left:
        # Give the uploader a unique key, but don't let it directly overwrite our queue blindly
        uploaded = st.file_uploader(
            "Drop classroom images or recordings",
            type=["jpg", "jpeg", "png", "mp4"],
            accept_multiple_files=True,
            help="JPG, PNG up to 200 MB · MP4 up to 500 MB",
            label_visibility="collapsed",
            key="file_uploader_widget"  # Added widget key
        )
        
        # Only append NEW files to our session state tracking list 
        # to avoid overwriting removals
        if uploaded:
            for file in uploaded:
                # Avoid adding duplicates if the user keeps them in the uploader zone
                if file.name not in [f.name for f in st.session_state.uploaded_files]:
                    st.session_state.uploaded_files.append(file)

        files = st.session_state.uploaded_files
        st.markdown("##### Queue")
        
        with st.container(border=True):
            if not files:
                st.markdown(
                    "<div style='text-align:center;padding:18px 0;color:#b0b8cc;"
                    "font-size:0.85rem;'>📄 No files selected yet</div>",
                    unsafe_allow_html=True,
                )
            else:
                hdr = st.columns([4, 1, 1])
                hdr[0].caption("FILE")
                hdr[1].caption("SIZE")
                hdr[2].caption("")
                
                for i, f in enumerate(files):
                    row = st.columns([4, 1, 1])
                    icon = "🎬" if f.name.lower().endswith(".mp4") else "🖼️"
                    row[0].write(f"{icon}  **{f.name}**")
                    row[1].write(f"{round(f.size / 1024, 1)} KB")
                    
                    if row[2].button("Remove", key=f"_rm_{i}_{f.name[:5]}"):
                        # 1. Remove from our master queue list
                        st.session_state.uploaded_files = [
                            x for x in files if x.name != f.name
                        ]
                        # 2. ALSO clear it from the uploader widget's internal state so it doesn't re-trigger
                        if st.session_state.file_uploader_widget:
                            st.session_state.file_uploader_widget = [
                                x for x in st.session_state.file_uploader_widget if x.name != f.name
                            ]
                        st.rerun()

    with right:
        with st.container(border=True):
            st.markdown(
                "<div style=\"font-family:'Sora',sans-serif;font-weight:700;"
                "font-size:0.95rem;color:#1a2340;margin-bottom:8px;\">"
                "Ready to analyze</div>",
                unsafe_allow_html=True,
            )
            st.markdown(
                "<div style='font-size:0.84rem;color:#8a95b0;line-height:1.55;"
                "margin-bottom:16px;'>"
                "Upload files and start analysis to begin processing with our "
                "neural pipeline."
                "</div>",
                unsafe_allow_html=True,
            )
            st.markdown('<div class="brand-btn">', unsafe_allow_html=True)
            
            # Use the tracking list directly for the disable check
            start = st.button("Start analysis  →", use_container_width=True,
                              key="_start_analysis",
                              disabled=not st.session_state.uploaded_files)
            st.markdown('</div>', unsafe_allow_html=True)
            
            if start:
                # Get the first mp4 file from the queue
                video_file = None
                for f in st.session_state.uploaded_files:
                    if f.name.lower().endswith(".mp4"):
                        video_file = f
                        break

                if not video_file:
                    st.error("Please upload an MP4 video file!")
                else:
                    try:
                        # Send video to Flask backend
                        response = requests.post(
                            "http://127.0.0.1:5000/upload",
                            headers={
                                "Authorization": f"Bearer {st.session_state.token}"
                            },
                            files={"video": (video_file.name, video_file.getvalue(), "video/mp4")}
                        )

                        if response.status_code == 200:
                            data = response.json()
                            # Store session id for later use
                            st.session_state.current_session_id = data["session_id"]
                            st.session_state.analysis_progress = 0
                            st.session_state.current_page = "processing"
                            st.query_params["page"] = "processing"
                            st.rerun()
                        else:
                            st.error("Upload failed! Please try again.")

                    except Exception as e:
                        st.error("Cannot connect to server. Is Flask running?")

            st.caption(
                "By proceeding, you agree to StudenTion's data-processing "
                "policy for educational research."
            )