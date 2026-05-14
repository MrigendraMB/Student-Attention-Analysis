import streamlit as st

def show():
    st.title("Analysis Reports")

    st.write("View historical engagement data.")

    col1, col2 = st.columns([3, 1])

    with col2:
        st.metric("Average Engagement", "84.2%")

    st.divider()

    # FAKE DATA (replace later)
    data = [
        ("Psychology_101.mp4", "88%"),
        ("Neuroscience.mp4", "72%"),
        ("Ethics_Workshop.mp4", "94%"),
        ("Sociology_Lec.mp4", "65%"),
    ]

    for file, score in data:
        col1, col2, col3 = st.columns([3, 1, 1])

        with col1:
            st.write(f"📄 {file}")

        with col2:
            st.progress(int(score.replace("%", "")) / 100)

        with col3:
            st.write(score)

        st.divider()