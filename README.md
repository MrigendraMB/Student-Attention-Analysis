# StudenTion — refactored

A focused refactor of the Streamlit app. Same content and brand direction
(deep blue, Sora + Inter, editorial card layouts) but rebuilt to work
**with** Streamlit instead of against it.

## What was broken (and what changed)

| Before | Cause | After |
|---|---|---|
| Black box around the password "eye" toggle on login | Global `.stButton > button` rule stomped every internal Streamlit button | All button colors are scoped under `.brand-btn` / `.ghost-btn` wrappers |
| Empty white box above "Welcome Back" | Real widgets were wrapped in `st.markdown('<div>')` opener-only tags — Streamlit inserted its own block wrappers inside | Real widgets are siblings of HTML, never wrapped in it |
| Left hero clipped to "Atte…" / "into…" | `st.columns([42, 58])` then `width:42%` inside — double-narrowing | Single native column + self-contained `.auth-hero` block |
| "Keep me signed in" checkbox label invisible | Cascading color overrides bled into the label | Native checkbox with default visible label |
| "Create an account instead" button rendered as a wide solid-blue primary | Same global override stomped the intended outline style | Scoped `.ghost-btn` class with proper specificity |
| Sidebar nav implemented with **invisible buttons overlaid on fake HTML** | Hand-rolled hack | Replaced with `st.navigation` (native multipage routing) |
| Every page repeated `<div class="stui-main">…</div>` openers | Layout sat on unclosed HTML containers — fragile | Standard `st.container(border=True)` + columns |
| Custom session-state router in `app.py` | Reinvented `st.navigation` | Uses `st.navigation` with `position="hidden"` for the auth gate |
| Data tables rendered as raw HTML | No sort / no scroll / no a11y | `st.dataframe` with `column_config.ProgressColumn` for confidence bars |

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

Requires Streamlit ≥ 1.36 (for `st.navigation` + `st.Page`).

## Project layout

```
Studention/
├── app.py                  # entry — sets up st.navigation + auth gate
├── styles.py               # scoped CSS (NO global button overrides)
├── requirements.txt
├── .streamlit/config.toml  # theme + hide top toolbar
├── components/
│   └── shell.py            # sidebar branding + page_header()
├── utils/
│   └── state.py            # session defaults + logout()
└── pages/
    ├── login.py            # auth (fixed)
    ├── home.py
    ├── upload.py           # real st.file_uploader, no fake drop-zone overlay
    ├── processing.py
    ├── extraction_done.py
    ├── results.py          # st.bar_chart + st.dataframe with progress column
    ├── reports.py          # native dataframe with date + progress columns
    ├── profile.py
    ├── settings.py         # native st.radio sections
    └── help.py
```

## Design conventions

- **Tokens** live as CSS custom properties in `styles.py` (`--brand`, `--ink`, `--surface`, …). Pages reference them via class names rather than copy-pasted hex values.
- **Cards** use `st.container(border=True)` instead of `<div class="card">` so layout stays accessible and resizes naturally.
- **Headers** use `components.shell.page_header(tag, kind, title, subtitle)` for consistency.
- **Buttons** that need brand styling are wrapped in `<div class="brand-btn">…</div>` or `<div class="ghost-btn">…</div>`. Everything else uses the default Streamlit button.
- **Navigation** is controlled entirely by `st.navigation` in `app.py`. Cross-page jumps use `st.switch_page("pages/x.py")`.
