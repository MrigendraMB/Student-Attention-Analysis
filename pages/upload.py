import streamlit as st

def show():
    st.title("Upload Study Session")

    uploaded_files = st.file_uploader(
        "Upload files",
        accept_multiple_files=True,
        type=["mp4", "jpg", "png"]
    )

    if uploaded_files:
        st.success(f"{len(uploaded_files)} files uploaded")

    if st.button("Start Analysis", use_container_width=True):
        if uploaded_files:
            st.session_state.files = uploaded_files
            st.session_state.page = "analysis"
            st.rerun()
        else:
            st.warning("Upload files first")

    if st.button("Back"):
        st.session_state.page = "dashboard"
        st.rerun()