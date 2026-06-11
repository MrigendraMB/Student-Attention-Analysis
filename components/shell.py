"""
Shared shell helpers — sidebar header + nav + user footer, plus page header.

The sidebar is rendered ONCE per request by app.py.
"""
from __future__ import annotations

from typing import Callable

import streamlit as st

from utils.state import logout


def _inject_sidebar_lock_css() -> None:
    st.markdown(
        """
        <style>
        /* Hide collapse / close affordances */
        [data-testid="stSidebarCollapseButton"],
        [data-testid="stSidebarCollapsedControl"],
        [data-testid="collapsedControl"],
        button[kind="header"][aria-label*="idebar"] {
            display: none !important;
            visibility: hidden !important;
            width: 0 !important; height: 0 !important;
            pointer-events: none !important;
        }
        /* Lock sidebar permanently open */
        section[data-testid="stSidebar"] {
            transform: none !important;
            visibility: visible !important;
            min-width: 244px !important;
            width: 244px !important;
            margin-left: 0 !important;
        }
        section[data-testid="stSidebar"] > div { width: 244px !important; }

        /* Hide Streamlit's auto page-nav */
        [data-testid="stSidebarNav"] { display: none !important; }

        /* Tighten the vertical stack inside the sidebar */
        section[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
            gap: 2px !important;
        }
        section[data-testid="stSidebar"] [data-testid="stElementContainer"] {
            margin: 0 !important;
        }

        /* Group label */
        .st-nav-group-label {
            font-size: 0.68rem;
            font-weight: 700;
            letter-spacing: 0.09em;
            text-transform: uppercase;
            color: #8a95b0;
            padding: 16px 12px 6px;
            margin-bottom: 16px;
        }

        /* Nav buttons — base (inactive) */
        section[data-testid="stSidebar"] .stButton > button {
            width: 100%;
            justify-content: flex-start;
            text-align: left;
            background: transparent;
            border: none;
            color: #4a5878;
            font-weight: 500;
            font-size: 0.9rem;
            padding: 8px 12px;
            margin-top: 4px;
            margin-bottom: 4px;
            border-radius: 8px;
            min-height: 0;
            line-height: 1.3;
        }
        section[data-testid="stSidebar"] .stButton > button p {
            margin: 0;
            font-size: 0.9rem;
            font-weight: 500;
        }
        section[data-testid="stSidebar"] .stButton > button:hover {
            background: #eef2fb;
            color: #1e2a78;
        }
        /* Active nav button — uses Streamlit's primary button type */
        section[data-testid="stSidebar"] .stButton > button[kind="primary"],
        section[data-testid="stSidebar"] [data-testid="stBaseButton-primary"] {
            background: #dbeafe !important;
            color: #1e2a78 !important;
            font-weight: 700 !important;
            border: none !important;
            box-shadow: inset 3px 0 0 #1d4ed8 !important;
        }
        section[data-testid="stSidebar"] .stButton > button[kind="primary"] p,
        section[data-testid="stSidebar"] [data-testid="stBaseButton-primary"] p {
            color: #1e2a78 !important;
            font-weight: 700 !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def sidebar_chrome(
    pages: dict | None = None,
    current: str | None = None,
    on_select: Callable[[str], None] | None = None,
) -> None:
    """Brand + nav + user footer in the native sidebar."""
    _inject_sidebar_lock_css()

    with st.sidebar:
        # Brand
        st.markdown(
            """
            <div style="padding:6px 4px 14px;border-bottom:1px solid #f0f3fa;margin-bottom:6px;">
              <div style="display:flex;align-items:center;gap:8px;
                          font-family:'Plus Jakarta Sans',sans-serif;
                          font-weight:800;font-size:1.05rem;color:#1a2340;">
                🎓 StudenTion
              </div>
              <div style="font-size:0.65rem;color:#8a95b0;text-transform:uppercase;
                          letter-spacing:0.09em;margin-top:2px;">
                Attention into Insight
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if pages and on_select:
            groups: dict[str, list[tuple[str, dict]]] = {}
            for key, meta in pages.items():
                grp = meta.get("group")
                if not grp:
                    continue
                groups.setdefault(grp, []).append((key, meta))

            for group_name, items in groups.items():
                st.markdown(
                    f"<div class='st-nav-group-label'>{group_name}</div>",
                    unsafe_allow_html=True,
                )
                for key, meta in items:
                    is_active = key == current
                    if st.button(
                        f"{meta['icon']}  {meta['label']}",
                        key=f"_nav_{key}",
                        use_container_width=True,
                        type="primary" if is_active else "secondary",
                    ):
                        on_select(key)
                        st.rerun()

        # Footer
        st.markdown("<div style='flex:1;min-height:14vh'></div>", unsafe_allow_html=True)
        st.divider()
        name = st.session_state.get("user_name", "User")
        email = st.session_state.get("user_email", "")
        st.markdown(
            f"""
            <div style="display:flex;align-items:center;gap:10px;padding:6px 4px 10px;">
              <div style="width:32px;height:32px;border-radius:50%;background:#1e3a8a;
                          color:#fff;display:flex;align-items:center;justify-content:center;
                          font-weight:700;font-size:0.78rem;">
                {name[0] if name else "U"}
              </div>
              <div style="line-height:1.25;">
                <div style="font-size:0.82rem;font-weight:600;color:#1a2340;">{name}</div>
                <div style="font-size:0.7rem;color:#8a95b0;">{email}</div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Sign out", use_container_width=True, key="_sb_signout"):
            logout()


def page_header(tag: str, tag_kind: str, title: str, subtitle: str) -> None:
    st.markdown(
        f"""
        <span class="tag tag-{tag_kind}">{tag}</span>
        <h1 class="section-title">{title}</h1>
        <p class="section-sub">{subtitle}</p>
        """,
        unsafe_allow_html=True,
    )
