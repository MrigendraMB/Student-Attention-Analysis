import streamlit as st
import time
import pandas as pd
import random

def show():
    st.title("Analyzing...")

    if "files" not in st.session_state:
        st.warning("No files uploaded")
        return

    files = st.session_state.files
    progress = st.progress(0)
    results = []

    for i, file in enumerate(files):
        st.write(f"Processing {file.name}")
        time.sleep(1.5)

        score = round(random.uniform(0.6, 0.95), 2)

        results.append({
            "File": file.name,
            "Score": score,
            "Status": "Attentive" if score > 0.75 else "Distracted"
        })

        progress.progress((i + 1) / len(files))

    df = pd.DataFrame(results)
    st.session_state.results = df

    st.success("Analysis Complete!")

    if st.button("Go to Results"):
        st.session_state.page = "results"
        st.rerun()