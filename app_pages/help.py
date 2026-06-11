"""Help center — StudenTion specific guides."""
import streamlit as st
from components.shell import page_header


def render() -> None:

    page_header(
        tag="Help center",
        tag_kind="gray",
        title="How can we help?",
        subtitle="Guides and troubleshooting for StudenTion attention analysis system.",
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # -------------------------------
    # How it works section
    # -------------------------------
    st.markdown("##### How it works")
    with st.container(border=True):
        st.markdown(
            """
            <div style="font-size:0.88rem;color:#5a6480;line-height:1.8;">
            <b>Step 1 - Upload</b> → Go to Upload page and select your classroom MP4 video.<br>
            <b>Step 2 - Processing</b> → Our AI analyzes faces, head pose and attention frame by frame.<br>
            <b>Step 3 - Results</b> → View per-student attention scores, timeline graph and processed video.<br>
            <b>Step 4 - Export</b> → Download summary CSV, frame data CSV or the processed video.
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # -------------------------------
    # Understanding attention metrics
    # -------------------------------
    st.markdown("##### Understanding attention metrics")

    cols = st.columns(3)
    for col, (color, bg, label, desc) in zip(cols, [
        ("#15803d", "#dcfce7", "🟢 Attentive",
         "Student is looking forward. Yaw angle ≤ 20° and pitch angle ≤ 15°."),
        ("#92400e", "#fef9c3", "🟡 Partial",
         "Student is slightly turned. Yaw between 20°–35° or pitch between 15°–25°."),
        ("#b91c1c", "#fee2e2", "🔴 Inattentive",
         "Student is turned away. Yaw > 35° or pitch > 25°."),
    ]):
        with col:
            st.markdown(
                f"""
                <div style="background:{bg};border-radius:10px;padding:14px;">
                  <div style="font-size:0.88rem;font-weight:700;color:{color};
                              margin-bottom:6px;">{label}</div>
                  <div style="font-size:0.78rem;color:#5a6480;line-height:1.5;">
                    {desc}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)

    # -------------------------------
    # FAQ
    # -------------------------------
    st.markdown("##### Frequently asked questions")

    faqs = [
        ("What video formats are supported?",
         "Currently only MP4 videos are supported. Make sure your video is clear and well-lit for best results."),
        ("How many students can be detected?",
         "By default up to 7 students. You can change this in Settings → Analysis engine → Maximum students to detect."),
        ("Why are some students not detected?",
         "Students sitting far from the camera or looking completely down may not be detected. Ensure good lighting and camera placement."),
        ("What do the yaw and pitch values mean?",
         "Yaw = left/right head rotation. Pitch = up/down head rotation. Both are in degrees."),
        ("How do I download the results?",
         "Go to Results page. You can download the processed video, summary CSV and frame data CSV from there."),
        ("Why is processing taking long?",
         "Processing time depends on video length and number of students. A 1 minute video typically takes 2-3 minutes to process."),
    ]

    for question, answer in faqs:
        with st.container(border=True):
            st.markdown(
                f"""
                <div style="font-size:0.88rem;font-weight:700;color:#1a2340;
                            margin-bottom:6px;"> {question}</div>
                <div style="font-size:0.82rem;color:#5a6480;line-height:1.6;">
                    {answer}</div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)

    # -------------------------------
    # Tips for best results
    # -------------------------------
    st.markdown("##### Tips for best results")
    with st.container(border=True):
        st.markdown(
            """
            <div style="font-size:0.85rem;color:#5a6480;line-height:1.9;">
            -> Place the camera directly in front of students at eye level.<br>
            -> Ensure good and even lighting in the classroom.<br>
            -> Keep students within 1–3 meters from the camera.<br>
            -> Use videos with at least 720p resolution for better detection.<br>
            -> Avoid videos where students are partially blocked by objects.<br>
            -> Adjust detection threshold in Settings for your specific classroom setup.
            </div>
            """,
            unsafe_allow_html=True,
        )