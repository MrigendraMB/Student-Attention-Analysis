"""
StudenTion — entry point.

Custom session-state router (instead of st.navigation) so it works on every
Streamlit version, supports deep links via query params (?page=upload or
/upload via the sidebar nav), and renders a STATIC, always-open sidebar.
"""
import streamlit as st

from styles import inject_global_css
from utils.state import init_state
from streamlit_cookies_controller import CookieController
import time

st.set_page_config(
    page_title="StudenTion — Attention into Insight",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

init_state()

if "cookie" not in st.session_state:
    st.session_state.cookie = CookieController(key="cookies")

cookie = CookieController(key="auth_cookies")
st.session_state.cookie = cookie

all_cookies = cookie.getAll()

st.session_state.setdefault("_cookie_tries", 0)

if all_cookies is None and st.session_state._cookie_tries < 3:
    st.session_state._cookie_tries += 1
    time.sleep(0.2)
    st.rerun()

if not st.session_state.get("logged_in"):
    token = cookie.get("token")
    username = cookie.get("username")
    email = cookie.get("email")

    if token and username:
        st.session_state.logged_in = True
        st.session_state.token = token
        st.session_state.user_name = username
        st.session_state.user_email = email or ""
        st.session_state._cookie_tries = 0
        st.rerun()

inject_global_css()

# --------------------------------------------------------------------------- #
# Page registry
# --------------------------------------------------------------------------- #
# key -> (module path, label, emoji icon, group)
PAGES: dict[str, dict] = {
    "home":     {"module": "app_pages.home",     "label": "Home",     "icon": "", "group": "Workspace"},
    "upload":   {"module": "app_pages.upload",   "label": "Upload",   "icon": "", "group": "Workspace"},
    "results":  {"module": "app_pages.results",  "label": "Results",  "icon": "", "group": "Workspace"},
    "reports":  {"module": "app_pages.reports",  "label": "Reports",  "icon": "", "group": "Workspace"},
    "profile":  {"module": "app_pages.profile",  "label": "Profile",  "icon": "", "group": "Account"},
    "settings": {"module": "app_pages.settings", "label": "Settings", "icon": "", "group": "Account"},
    "help":     {"module": "app_pages.help",     "label": "Help",     "icon": "", "group": "Account"},
    # Hidden pipeline pages — reachable programmatically, not in nav.
    "processing":      {"module": "app_pages.processing",      "label": "Processing",      "icon": "", "group": None},
    "extraction_done": {"module": "app_pages.extraction_done", "label": "Extraction done", "icon": "", "group": None},
}
DEFAULT_PAGE = "home"


def _resolve_page_from_query() -> str | None:
    """Allow deep links like /?page=upload (and legacy /upload path)."""
    qp = st.query_params
    # Preferred: ?page=upload
    if "page" in qp:
        val = qp["page"]
        if isinstance(val, list):
            val = val[0]
        if val in PAGES:
            return val
    # Path-style fallback: if user types /upload manually we can't read the
    # path in Streamlit, but ?page= covers programmatic deep links.
    return None


def _render(module_path: str) -> None:
    mod = __import__(module_path, fromlist=["render"])
    mod.render()


def _set_page(key: str) -> None:
    st.session_state.current_page = key
    st.query_params["page"] = key


# --------------------------------------------------------------------------- #
# Auth gate
# --------------------------------------------------------------------------- #
if not st.session_state.get("logged_in", False):
    _render("app_pages.login")
    st.stop()

# --------------------------------------------------------------------------- #
# Resolve current page (query string wins on first load)
# --------------------------------------------------------------------------- #
if "current_page" not in st.session_state:
    st.session_state.current_page = _resolve_page_from_query() or DEFAULT_PAGE
else:
    qp_page = _resolve_page_from_query()
    if qp_page and qp_page != st.session_state.current_page:
        st.session_state.current_page = qp_page

current = st.session_state.current_page
if current not in PAGES:
    current = DEFAULT_PAGE
    st.session_state.current_page = current

# --------------------------------------------------------------------------- #
# Sidebar nav (static, always visible)
# --------------------------------------------------------------------------- #
from components.shell import sidebar_chrome  # noqa: E402

sidebar_chrome(PAGES, current, _set_page)

# --------------------------------------------------------------------------- #
# Render selected page
# --------------------------------------------------------------------------- #
_render(PAGES[current]["module"])
