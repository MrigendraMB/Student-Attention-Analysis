"""
Global CSS — v2.

Fixes over v1
-------------
* Streamlit's top header was overlapping page content → header is now
  fully hidden AND block-container has explicit top padding.
* Typography upgraded to Plus Jakarta Sans (display) + Inter (body) for a
  more premium, modern feel that matches the reference design.
* Hero title scales up dramatically (matches the giant "StudenTion" wordmark
  in the reference screenshot).
* Sidebar gets proper brand block + softer divider; nav items get a touch
  of weight + accent on the active item.
"""
import streamlit as st


_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Inter:wght@300;400;500;600;700&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,300..700,0..1,-50..200');

/* Material Symbols helper */
.msi{font-family:'Material Symbols Rounded';font-weight:500;font-style:normal;line-height:1;
letter-spacing:normal;text-transform:none;display:inline-block;white-space:nowrap;
word-wrap:normal;direction:ltr;-webkit-font-smoothing:antialiased;
font-feature-settings:'liga';vertical-align:middle;
font-variation-settings:'FILL' 0,'wght' 500,'GRAD' 0,'opsz' 24;}
.msi.fill{font-variation-settings:'FILL' 1,'wght' 500,'GRAD' 0,'opsz' 24;}
.msi.bold{font-variation-settings:'FILL' 0,'wght' 700,'GRAD' 0,'opsz' 24;}
.msi.brand{color:var(--brand-2);} .msi.teal{color:#0f766e;}
.msi.muted{color:var(--muted);} .msi.white{color:#fff;}

:root {
    --bg:          #f4f6fb;
    --surface:     #ffffff;
    --surface-2:   #f8faff;
    --ink:         #0f1a3d;
    --ink-2:       #4a5878;
    --muted:       #8a95b0;
    --line:        #e8ecf5;
    --line-2:      #dde3f0;
    --brand:       #1e2a78;
    --brand-2:     #1d4ed8;
    --accent:      #0ea5e9;
    --accent-soft: #dbeafe;
    --teal:        #5eead4;
    --teal-soft:   #ccfbf1;
    --ok:          #16a34a;
    --warn:        #f59e0b;
    --bad:         #dc2626;
    --radius:      14px;
    --radius-sm:   8px;
    --shadow-sm:   0 1px 2px rgba(15, 23, 42, 0.04);
    --shadow-md:   0 10px 30px rgba(30, 42, 120, 0.10);
    --shadow-lg:   0 20px 50px rgba(30, 42, 120, 0.18);
}

html, body, [class*="st-emotion"], .stApp {
    font-family: 'Inter', system-ui, -apple-system, sans-serif;
    color: var(--ink);
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
}
.stApp { background: var(--bg); }

/* Hide ALL Streamlit chrome that was overlapping content. */
#MainMenu { visibility: hidden; }
footer    { visibility: hidden; }
header[data-testid="stHeader"] { display: none !important; height: 0 !important; }
[data-testid="stDecoration"]   { display: none !important; }
[data-testid="stToolbar"]      { display: none !important; }

/* Generous top padding so content never sits under the (now hidden) header. */
.block-container {
    padding-top: 2.5rem !important;
    padding-bottom: 3rem;
    padding-left: 2.5rem;
    padding-right: 2.5rem;
    max-width: 1240px;
}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {
    background: var(--surface);
    border-right: 1px solid var(--line);
}
[data-testid="stSidebar"] .block-container { padding-top: 1.5rem; }

[data-testid="stSidebarNav"] {
    padding-top: 0.25rem;
}
[data-testid="stSidebarNav"] a {
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 500 !important;
    font-size: 0.9rem !important;
    color: var(--ink-2) !important;
    margin: 2px 6px !important;
    padding: 8px 12px !important;
}
[data-testid="stSidebarNav"] a:hover {
    background: var(--accent-soft) !important;
    color: var(--brand) !important;
}
[data-testid="stSidebarNav"] a[aria-current="page"] {
    background: var(--accent-soft) !important;
    color: var(--brand) !important;
    font-weight: 700 !important;
    border-right: 3px solid var(--brand-2) !important;
}

/* ---------- Typography helpers ---------- */
.tag {
    display: inline-flex; align-items: center; gap: 6px;
    padding: 5px 13px; border-radius: 999px;
    font-size: 0.7rem; font-weight: 700;
    text-transform: uppercase; letter-spacing: 0.09em;
    margin-bottom: 22px;
}
.tag-blue  { background: #dbeafe; color: #1d4ed8; }
.tag-teal  { background: var(--teal-soft); color: #0f766e; }
.tag-green { background: #dcfce7; color: #16a34a; }
.tag-gray  { background: #f1f5f9; color: #64748b; }

.display-xl {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 4.8rem; font-weight: 800;
    color: var(--ink); line-height: 1.0;
    letter-spacing: -0.035em;
    margin: 0 0 18px;
}
.section-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 2rem; font-weight: 800;
    color: var(--ink); line-height: 1.15;
    letter-spacing: -0.02em;
    margin: 0 0 8px;
}
.section-sub {
    color: var(--ink-2);
    font-size: 0.98rem; line-height: 1.65;
    margin: 0 0 24px;
    max-width: 560px;
}
.field-label {
    font-size: 0.72rem; font-weight: 700;
    color: var(--ink-2);
    text-transform: uppercase; letter-spacing: 0.07em;
    margin: 0 0 4px; display: block;
}

.badge-attentive  { display:inline-block; background:#dcfce7; color:#16a34a;
                    padding:3px 10px; border-radius:20px; font-size:0.72rem; font-weight:700; }
.badge-distracted { display:inline-block; background:#fee2e2; color:#dc2626;
                    padding:3px 10px; border-radius:20px; font-size:0.72rem; font-weight:700; }

[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: var(--radius) !important;
    border-color: var(--line) !important;
}

/* ---------- Inputs ---------- */
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-baseweb="select"] > div {
    border-radius: var(--radius-sm) !important;
    font-size: 0.92rem !important;
    border-color: var(--line-2) !important;
}
[data-testid="stTextInput"] input:focus,
[data-testid="stTextArea"] textarea:focus {
    border-color: var(--brand) !important;
    box-shadow: 0 0 0 3px rgba(30,42,120,0.10) !important;
}

/* ---------- Buttons (scoped) ---------- */
.brand-btn [data-testid="stBaseButton-secondary"],
.brand-btn [data-testid="stBaseButton-primary"] {
    background: var(--brand) !important;
    color: #fff !important;
    border: 1px solid var(--brand) !important;
    font-weight: 600 !important;
    border-radius: 10px !important;
    padding: 0.65rem 1.2rem !important;
    box-shadow: 0 8px 20px rgba(30, 42, 120, 0.25) !important;
    transition: transform 0.15s ease, box-shadow 0.15s ease !important;
}
.brand-btn [data-testid="stBaseButton-secondary"]:hover,
.brand-btn [data-testid="stBaseButton-primary"]:hover {
    background: var(--brand-2) !important;
    border-color: var(--brand-2) !important;
    transform: translateY(-1px);
    box-shadow: 0 12px 26px rgba(30, 42, 120, 0.30) !important;
}
.ghost-btn [data-testid="stBaseButton-secondary"] {
    background: transparent !important;
    color: var(--ink) !important;
    border: 1px solid transparent !important;
    font-weight: 600 !important;
    border-radius: 10px !important;
}
.ghost-btn [data-testid="stBaseButton-secondary"]:hover {
    color: var(--brand-2) !important;
    background: var(--accent-soft) !important;
}

/* ---------- Login hero ---------- */
.auth-hero {
    background: linear-gradient(150deg, #1e2a78 0%, #1d4ed8 55%, #0284c7 100%);
    color: #fff;
    border-radius: 18px;
    padding: 36px 32px;
    min-height: 520px;
    display: flex; flex-direction: column; justify-content: space-between;
    position: relative; overflow: hidden;
}
.auth-hero::before {
    content:''; position:absolute; top:-110px; right:-110px;
    width:280px; height:280px; border-radius:50%;
    background:rgba(255,255,255,0.06);
}
.auth-hero h1 {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 2.8rem; line-height: 1.05; font-weight: 800;
    margin: 28px 0 14px; letter-spacing: -0.02em;
}
.auth-hero h1 .accent { color: #7dd3fc; }
.auth-hero p.lede {
    color: rgba(255,255,255,0.82);
    font-size: 0.96rem; line-height: 1.65;
    max-width: 340px; margin: 0;
}
.auth-hero .logo {
    display: flex; align-items: center; gap: 10px;
    font-family: 'Plus Jakarta Sans', sans-serif; font-weight: 700;
}
.auth-hero .logo .box {
    width: 34px; height: 34px;
    background: rgba(255,255,255,0.18); border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
}
.auth-hero blockquote {
    margin: 0; background: rgba(255,255,255,0.10);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 12px; padding: 18px;
    font-style: italic; font-size: 0.88rem; line-height: 1.55;
    color: rgba(255,255,255,0.92);
}
.auth-hero blockquote footer {
    margin-top: 8px; font-style: normal;
    color: rgba(255,255,255,0.6); font-size: 0.75rem;
}

.auth-title {
    font-family:'Plus Jakarta Sans',sans-serif; font-weight:800;
    font-size:2rem; color:var(--ink); margin: 0 0 6px;
    letter-spacing: -0.02em;
}
.auth-subtitle { color: var(--muted); font-size: 0.94rem; margin: 0 0 22px; }
.auth-row-end  { display:flex; justify-content:flex-end; }
.auth-link     { color: var(--brand-2); font-weight: 600; text-decoration: none; }
.auth-divider {
    display:flex; align-items:center; gap:12px;
    color:#b0b8cc; font-size:0.75rem;
    margin:20px 0 14px; text-transform:uppercase; letter-spacing:0.08em;
}
.auth-divider::before, .auth-divider::after {
    content:''; flex:1; height:1px; background:var(--line);
}
.auth-foot { text-align:center; margin-top:18px; font-size:0.85rem; color:var(--muted); }

/* ---------- Hero engagement card (home) ---------- */
.hero-card {
    background: linear-gradient(140deg, #d9f5ee 0%, #c8ede4 50%, #b8e5db 100%);
    border-radius: 22px;
    padding: 28px;
    min-height: 360px;
    position: relative;
    box-shadow: var(--shadow-lg);
    overflow: hidden;
}
.hero-card .watermark {
    position: absolute; left: 28px; top: 90px;
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.15rem; font-weight: 600;
    color: rgba(15, 26, 61, 0.18);
    letter-spacing: -0.01em;
}
.hero-stat {
    position: absolute; top: 28px; right: 28px;
    background: #fff;
    border-radius: 14px;
    padding: 12px 18px;
    box-shadow: 0 10px 24px rgba(15, 26, 61, 0.10);
    display: flex; align-items: center; gap: 12px;
}
.hero-stat .icon-box {
    width: 38px; height: 38px; border-radius: 10px;
    background: #0f1a3d; color: #5eead4;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.1rem;
}
.hero-stat .label {
    font-size: 0.62rem; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.08em; color: var(--muted);
}
.hero-stat .value {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.35rem; font-weight: 800; color: var(--ink);
    line-height: 1;
}
.hero-insight {
    position: absolute; bottom: 28px; left: 28px; right: 28px;
    background: rgba(255,255,255,0.92);
    backdrop-filter: blur(6px);
    border-radius: 14px;
    padding: 14px 16px;
    box-shadow: 0 6px 20px rgba(15, 26, 61, 0.08);
}
.hero-insight .kicker {
    font-size: 0.62rem; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.09em; color: var(--muted);
    margin-bottom: 4px;
}
.hero-insight .body {
    font-size: 0.86rem; color: var(--ink); line-height: 1.5;
}

/* ---------- How it works cards ---------- */
.hiw-card {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 26px;
    height: 100%;
    box-shadow: 0 1px 3px rgba(15,26,61,0.03);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.hiw-card:hover { transform: translateY(-3px); box-shadow: var(--shadow-md); }
.hiw-card.dark { background: var(--brand); border-color: var(--brand); color: #fff; }
.hiw-icon {
    width: 44px; height: 44px; border-radius: 12px;
    background: var(--accent-soft); color: var(--brand);
    display: flex; align-items: center; justify-content: center;
    font-size: 1.2rem; margin-bottom: 18px;
}
.hiw-icon.teal { background: var(--teal-soft); color: #0f766e; }
.hiw-icon.dark { background: rgba(255,255,255,0.12); color: #fff; }
.hiw-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.15rem; font-weight: 800; margin: 0 0 8px;
    letter-spacing: -0.01em;
}
.hiw-body {
    font-size: 0.88rem; line-height: 1.6; color: var(--ink-2);
}
.hiw-card.dark .hiw-body { color: rgba(255,255,255,0.78); }
.hiw-divider {
    height: 1px; background: var(--line); margin: 22px 0 14px;
}
.hiw-card.dark .hiw-divider { background: rgba(255,255,255,0.15); }
.hiw-tag {
    font-size: 0.65rem; font-weight: 700; letter-spacing: 0.12em;
    text-transform: uppercase; color: var(--muted);
}
.hiw-card.dark .hiw-tag { color: rgba(255,255,255,0.55); }

/* ---------- File Uploader Patch (Anti-Translation Override) ---------- */
/* 1. Style layout background container frame */
div[data-testid="stFileUploader"] {
    background: var(--surface) !important;
    border: 1px dashed var(--line-2) !important;
    border-radius: var(--radius) !important;
    padding: 16px !important;
}

div[data-testid="stFileUploader"] [data-baseweb="select"] > div {
    border: none !important;
    background: transparent !important;
    box-shadow: none !important;
    padding: 0 !important;
    height: auto !important;
    display: flex !important;
    flex-direction: row !important;
    align-items: center !important;
    gap: 12px !important;
}

/* 2. Format base action button elements and blank out corruptible text layers */
div[data-testid="stFileUploader"] button {
    background-color: var(--surface) !important;
    border: 1px solid var(--line-2) !important;
    border-radius: var(--radius-sm) !important;
    padding: 6px 14px !important;
    box-shadow: var(--shadow-sm) !important;
    height: 36px !important;
    min-width: 120px !important;
    position: relative !important;
    
    /* Makes original broken text layers invisible */
    color: transparent !important;
    font-size: 0px !important;
    line-height: 0 !important;
}

/* 3. Silence children spans/div layers within the button container */
div[data-testid="stFileUploader"] button * {
    color: transparent !important;
    font-size: 0px !important;
}

/* 4. Force-inject safe, hardcoded text layer bypass layout tracking rules */
div[data-testid="stFileUploader"] button::after {
    content: "Browse files" !important;
    color: var(--ink) !important;
    font-size: 0.88rem !important;
    font-weight: 500 !important;
    position: absolute !important;
    top: 50% !important;
    left: 50% !important;
    transform: translate(-50%, -50%) !important;
    white-space: nowrap !important;
    display: block !important;
}

/* 5. Ensure instructions segment stays readable */
div[data-testid="stFileUploaderDropzoneInstructions"] {
    display: flex !important;
    flex-direction: row !important;
    align-items: center !important;
    gap: 12px !important;
}
</style>
"""


def inject_global_css() -> None:
    st.markdown(_CSS, unsafe_allow_html=True)