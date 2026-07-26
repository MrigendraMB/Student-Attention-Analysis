"""Historical reports list — connected to Flask backend with live visual charts."""
import pandas as pd
import streamlit as st
import requests
import matplotlib.pyplot as plt
import numpy as np
from components.shell import page_header

BASE_URL = "http://127.0.0.1:5000"


def _create_pie_chart_fig(labels, values, colors):
    fig, ax = plt.subplots(figsize=(4.5, 4.5), facecolor='none')
    ax.set_facecolor('none')

    filtered_labels = []
    filtered_values = []
    filtered_colors = []
    for l, v, c in zip(labels, values, colors):
        if v > 0:
            filtered_labels.append(l)
            filtered_values.append(v)
            filtered_colors.append(c)

    if not filtered_values or sum(filtered_values) == 0:
        filtered_labels = ["No Data"]
        filtered_values = [100]
        filtered_colors = ["#cbd5e1"]

    wedges, texts, autotexts = ax.pie(
        filtered_values,
        labels=filtered_labels,
        autopct='%1.1f%%' if sum(values) > 0 else '',
        pctdistance=0.55,
        labeldistance=1.15,
        startangle=140,
        colors=filtered_colors,
        textprops=dict(color="#1a2340", weight="bold", fontsize=10.5),
        wedgeprops=dict(edgecolor='white', linewidth=2.5)
    )

    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(11)
        autotext.set_weight('bold')

    ax.set_title("Live Attention Distribution (Pie Chart)", fontsize=12, fontweight='bold', color='#1a2340', pad=12)
    plt.tight_layout()
    return fig


def _create_bar_chart_fig(categories, series):
    fig, ax = plt.subplots(figsize=(5.8, 4.2), facecolor='none')
    ax.set_facecolor('none')

    if not categories:
        ax.text(0.5, 0.5, "No Data Available", horizontalalignment='center', verticalalignment='center', transform=ax.transAxes, color="#64748b", fontsize=12)
        ax.set_axis_off()
        return fig

    x = np.arange(len(categories))
    width = 0.25 if len(series) > 1 else 0.4

    for i, s in enumerate(series):
        offset = (i - (len(series) - 1) / 2) * width
        rects = ax.bar(x + offset, s["data"], width, label=s["name"], color=s["color"], edgecolor='white', linewidth=1, alpha=0.9)
        for rect in rects:
            height = rect.get_height()
            if height > 0:
                ax.annotate(f'{height:.0f}%',
                            xy=(rect.get_x() + rect.get_width() / 2, height),
                            xytext=(0, 2),
                            textcoords="offset points",
                            ha='center', va='bottom', fontsize=8, fontweight='bold', color='#334155')

    ax.set_ylabel("Percentage (%)", fontsize=10, fontweight='bold', color='#334155')
    ax.set_xticks(x)
    ax.set_xticklabels(categories, rotation=20 if len(categories) > 4 else 0, ha='right' if len(categories) > 4 else 'center', fontsize=9, fontweight='bold', color='#334155')
    ax.set_ylim(0, 115)
    ax.legend(frameon=True, facecolor='#ffffff', edgecolor='#e2e8f0', fontsize=8.5)
    ax.grid(axis='y', linestyle='--', alpha=0.3)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#cbd5e1')
    ax.spines['bottom'].set_color('#cbd5e1')

    ax.set_title("Attention Breakdown (Bar Chart)", fontsize=12, fontweight='bold', color='#1a2340', pad=12)
    plt.tight_layout()
    return fig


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
        results = []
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
            subtitle=("Access historical attention data, live pie and bar chart analytics, "
                      "and behavioral insights from previous lecture sessions."),
        )
    with hdr_r:
        st.markdown(
            f"""
            <div style="background:#e0f7fa;border:1.5px solid #b2ebf2;border-radius:12px;
                        padding:16px 20px;">
              <div style="font-size:0.62rem;font-weight:700;text-transform:uppercase;
                          letter-spacing:0.09em;color:#0ea5e9;margin-bottom:4px;">
                <span class='msi' style='font-size:20px;vertical-align:-3px;'>trending_up</span> Average attention</div>
              <div style="font-family:'Sora',sans-serif;font-size:1.8rem;font-weight:800;
                          color:#1a2340;">{total_avg}%</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if not rows:
        st.info("No completed sessions yet. Upload a video to get started!")
        return

    # -------------------------------
    # Live Visual Analytics Section
    # -------------------------------
    st.markdown("##### 📊 Live Visual Analytics")

    # Session Selector for Charts
    chart_options = {"All Completed Sessions": "all"}
    for r in rows:
        chart_options[f"Session #{r['session_id']} — {r['File']} ({r['Date']})"] = r["session_id"]

    selected_chart_label = st.selectbox(
        "Select session for live charts",
        options=list(chart_options.keys()),
        index=0,
        key="_report_chart_session_select"
    )
    chart_session_id = chart_options[selected_chart_label]

    # Fetch visualization data from Flask backend
    pie_data = None
    bar_data = None

    if token:
        try:
            res_pie = requests.get(
                f"{BASE_URL}/visualization/pie-chart/{chart_session_id}",
                headers={"Authorization": f"Bearer {token}"}
            )
            if res_pie.status_code == 200:
                pie_data = res_pie.json()

            res_bar = requests.get(
                f"{BASE_URL}/visualization/bar-chart/{chart_session_id}",
                headers={"Authorization": f"Bearer {token}"}
            )
            if res_bar.status_code == 200:
                bar_data = res_bar.json()
        except Exception as e:
            st.warning(f"Could not load live visualization charts: {e}")

    # Render Charts side-by-side
    col_pie, col_bar = st.columns([1, 1.25], gap="medium")

    with col_pie:
        with st.container(border=True):
            if pie_data:
                fig_pie = _create_pie_chart_fig(
                    pie_data.get("labels", []),
                    pie_data.get("values", []),
                    pie_data.get("colors", [])
                )
                st.pyplot(fig_pie, use_container_width=True)
                plt.close(fig_pie)
            else:
                st.info("Pie chart data unavailable.")

    with col_bar:
        with st.container(border=True):
            if bar_data:
                fig_bar = _create_bar_chart_fig(
                    bar_data.get("categories", []),
                    bar_data.get("series", [])
                )
                st.pyplot(fig_bar, use_container_width=True)
                plt.close(fig_bar)
            else:
                st.info("Bar chart data unavailable.")

    st.markdown("<br>", unsafe_allow_html=True)

    # -------------------------------
    # AI Executive Summary Section
    # -------------------------------
    st.markdown("##### 📝 AI Executive Summary")
    with st.container(border=True):
        st.markdown(
            "Automated insights and pedagogical recommendations generated from classroom attention metrics."
        )

        sum_key = f"_ai_summary_{chart_session_id}"
        generate_clicked = st.button(
            "✨ Generate AI Summary" if sum_key not in st.session_state else "🔄 Re-generate AI Summary",
            key=f"_btn_gen_summary_{chart_session_id}"
        )

        if generate_clicked:
            if token:
                try:
                    with st.spinner("Generating AI summary for teacher..."):
                        res_sum = requests.get(
                            f"{BASE_URL}/summarize/{chart_session_id}",
                            headers={"Authorization": f"Bearer {token}"}
                        )
                        if res_sum.status_code == 200:
                            st.session_state[sum_key] = res_sum.json()
                        else:
                            st.error("Failed to generate summary from server.")
                except Exception as e:
                    st.warning(f"Could not connect to backend summary service: {e}")

        if sum_key in st.session_state:
            ai_summary_data = st.session_state[sum_key]
            summary_text = ai_summary_data.get("summary", "No summary available.")
            st.markdown(summary_text)
        else:
            st.info("Click **Generate AI Summary** above to generate an attention report tailored for your session.")

    st.markdown("<br>", unsafe_allow_html=True)

    # -------------------------------
    # Show sessions table
    # -------------------------------
    st.markdown("##### 📁 Session History")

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
        height=280,
    )

    # -------------------------------
    # View a previous session
    # -------------------------------
    st.markdown("##### View a previous session details")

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
