import streamlit as st
import pandas as pd

def show():
    st.title("Data Table Preview")

    st.write("Review extracted engagement dataset.")

    # SAMPLE DATA
    data = {
        "Student ID": ["STU-9402", "STU-8812", "STU-9433", "STU-7721"],
        "Status": ["Attentive", "Distracted", "Attentive", "Attentive"],
        "Gaze Score": [0.96, 0.42, 0.88, 0.97],
        "Timestamp": [
            "2023-11-24 09:15",
            "2023-11-24 09:15",
            "2023-11-24 09:16",
            "2023-11-24 09:17",
        ],
    }

    df = pd.DataFrame(data)

    col1, col2 = st.columns([3, 1])

    # TABLE
    with col1:
        st.dataframe(df, use_container_width=True)

    # EXPORT PANEL
    with col2:
        st.subheader("Export")

        if st.button("Export CSV"):
            csv = df.to_csv(index=False).encode("utf-8")
            st.download_button(
                "Download File",
                csv,
                "results.csv",
                "text/csv"
            )