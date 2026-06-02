# app.py
import streamlit as st
from pathlib import Path
from pages import login, register, dashboard, upload, analysis, results, reports, settings, help

# Page configuration
st.set_page_config(
    page_title="StudenTion | Student Attention Analysis",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

def load_css():
    """Load all CSS files from assets/styles directory"""
    css_dir = Path("assets/styles")
    css_dir.mkdir(parents=True, exist_ok=True)
    
    # List of all CSS files to load
    css_files = ["main.css", "components.css", "login.css", "register.css", 
                 "dashboard.css", "results.css", "reports.css", "settings.css", "help.css"]
    
    # Load each CSS file
    for css_file in css_files:
        css_path = css_dir / css_file
        if css_path.exists():
            with open(css_path, 'r') as f:
                st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Load all CSS
load_css()

# Initialize session state
if "page" not in st.session_state:
    st.session_state.page = "login"
if "user" not in st.session_state:
    st.session_state.user = None

# Router
def router():
    pages = {
        "login": login.show,
        "register": register.show,
        "dashboard": dashboard.show,
        "upload": upload.show,
        "analysis": analysis.show,
        "results": results.show,
        "reports": reports.show,
        "settings": settings.show,
        "help": help.show
    }
    pages.get(st.session_state.page, lambda: None)()

router()