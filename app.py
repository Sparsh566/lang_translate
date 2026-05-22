# ============================================================
# Linguify AI — Production-Grade Translation App (Enhanced)
# ============================================================

import streamlit as st
import datetime
from translator import LANGUAGES, LANG_NAMES, TARGET_LANGS, translate_text, detect_language, run_github_push
from theme import inject_custom_css, get_theme_colors, render_action_buttons

# ---- Page Setup ----

st.set_page_config(
    page_title="Linguify AI — Translate Anything",
    page_icon="✨",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ---- Constants ----

MAX_CHARS = 5000

# ---- Session State ----

if "source_text_area" not in st.session_state:
    st.session_state.source_text_area = ""
if "src_lang" not in st.session_state:
    st.session_state.src_lang = "Auto Detect"
if "tgt_lang" not in st.session_state:
    st.session_state.tgt_lang = "Hindi"
if "translated" not in st.session_state:
    st.session_state.translated = ""
if "error" not in st.session_state:
    st.session_state.error = ""
if "detected" not in st.session_state:
    st.session_state.detected = ""
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True  # Pitch-black dark mode default
if "history" not in st.session_state:
    st.session_state.history = []


def swap_languages():
    if st.session_state.src_lang == "Auto Detect":
        # Support dynamic swap with detected language
        if st.session_state.detected:
            det_lang = st.session_state.detected
            tgt = st.session_state.tgt_lang
            st.session_state.src_lang = tgt
            st.session_state.tgt_lang = det_lang
        return
    st.session_state.src_lang, st.session_state.tgt_lang = (
        st.session_state.tgt_lang,
        st.session_state.src_lang,
    )


def toggle_theme():
    st.session_state.dark_mode = not st.session_state.dark_mode


# ---- Theme Styling ----

dark = st.session_state.dark_mode
colors = get_theme_colors(dark)
inject_custom_css(dark, MAX_CHARS)

# ---- Sidebar ----

with st.sidebar:
    st.markdown("## 🚀 GitHub")
    st.caption("Push latest changes to remote repository.")
    if st.button("Push to GitHub", use_container_width=True):
        with st.spinner("Syncing with GitHub..."):
            success, msg = run_github_push()
            if success:
                st.success(msg)
            else:
                st.error(msg)

# ---- Floating Theme Switcher ----

st.markdown('<div class="theme-toggle-container">', unsafe_allow_html=True)
theme_emoji = "☀️" if dark else "🌙"
st.button(
    theme_emoji,
    on_click=toggle_theme,
    key="theme_toggle_btn"
)
st.markdown('</div>', unsafe_allow_html=True)

# ---- Main UI ----

# Centered Header branding
st.markdown(
    '<div class="app-header">'
    '<div class="brand-container">'
    '<p class="brand">✨ Linguify AI</p>'
    '<p class="subtitle">Seamless neural translations powered by open-source intelligence</p>'
    '</div>'
    '</div>',
    unsafe_allow_html=True,
)

# Language selectors
col_src, col_swap, col_tgt = st.columns([5, 1, 5])

with col_src:
    st.selectbox("Source Language", LANG_NAMES, key="src_lang")

with col_swap:
    st.markdown('<div class="swap-container">', unsafe_allow_html=True)
    st.button("⇄", on_click=swap_languages, help="Swap languages")
    st.markdown('</div>', unsafe_allow_html=True)

with col_tgt:
    st.selectbox("Target Language", TARGET_LANGS, key="tgt_lang")

# Space spacing
st.markdown('<div style="margin-top: 0.5rem;"></div>', unsafe_allow_html=True)

# Collapsible File Uploader Integration
with st.expander("📁 Import from Text File (.txt)"):
    uploaded_file = st.file_uploader(
        "Choose a text file",
        type=["txt"],
        label_visibility="collapsed",
        key="file_uploader_widget"
    )
    if uploaded_file is not None:
        try:
            file_content = uploaded_file.read().decode("utf-8").strip()
            if file_content:
                st.session_state.source_text_area = file_content
        except Exception as e:
            st.session_state.error = f"Error reading file: {str(e)}"

# Space spacing
st.markdown('<div style="margin-top: 0.5rem;"></div>', unsafe_allow_html=True)

# Source text input bound to st.session_state.source_text_area
source_text = st.text_area(
    "Enter text to translate",
    height=180,
    max_chars=MAX_CHARS,
    placeholder="Type or paste your content here to translate instantly...",
    label_visibility="collapsed",
    key="source_text_area"
)

char_count = len(source_text) if source_text else 0
counter_class = "char-counter limit" if char_count >= MAX_CHARS else "char-counter"
st.markdown(
    f'<div class="{counter_class}">{char_count:,} / {MAX_CHARS:,} characters</div>',
    unsafe_allow_html=True,
)

# Space spacing
st.markdown('<div style="margin-top: 0.5rem;"></div>', unsafe_allow_html=True)

# Full-width floating capsule action button
translate_clicked = st.button(
    "🔄  Translate", use_container_width=True, type="primary"
)

# ---- Translation Logic ----

if translate_clicked:
    st.session_state.error = ""
    st.session_state.translated = ""
    st.session_state.detected = ""

    text = source_text.strip() if source_text else ""

    if not text:
        st.session_state.error = "Please enter some text to translate."
    elif st.session_state.src_lang != "Auto Detect" and st.session_state.src_lang == st.session_state.tgt_lang:
        st.session_state.error = (
            f"Source and target languages are both set to "
            f"<strong>{st.session_state.src_lang}</strong>. Please choose different languages."
        )
    else:
        src_code = LANGUAGES[st.session_state.src_lang]
        tgt_code = LANGUAGES[st.session_state.tgt_lang]

        try:
            with st.spinner("Translating…"):
                result = translate_text(text, src_code, tgt_code)
                st.session_state.translated = result

                if st.session_state.src_lang == "Auto Detect":
                    detected = detect_language(text)
                    if detected:
                        st.session_state.detected = detected

                # Record successful translation to session history log
                timestamp = datetime.datetime.now().strftime("%H:%M")
                history_entry = {
                    "src": text,
                    "tgt": result,
                    "src_lang": st.session_state.src_lang,
                    "tgt_lang": st.session_state.tgt_lang,
                    "detected": st.session_state.detected,
                    "timestamp": timestamp
                }
                # Prevent duplicate consecutive records
                if not st.session_state.history or st.session_state.history[0]["src"] != text or st.session_state.history[0]["tgt"] != result:
                    st.session_state.history.insert(0, history_entry)

        except Exception as exc:
            msg = str(exc)
            if "not valid" in msg.lower() or "not supported" in msg.lower():
                st.session_state.error = "This language pair is not supported. Try a different combination."
            elif "connection" in msg.lower() or "timeout" in msg.lower():
                st.session_state.error = "Network error — please check your internet connection and try again."
            else:
                st.session_state.error = f"Translation failed: {msg}"

# ---- Output Section ----

if st.session_state.error:
    st.markdown(
        f'<div class="inline-error">{st.session_state.error}</div>',
        unsafe_allow_html=True,
    )

if st.session_state.translated:
    st.markdown("---")

    if st.session_state.detected:
        st.markdown(
            f'<span class="detected-badge">🔍 Detected language: {st.session_state.detected}</span>',
            unsafe_allow_html=True,
        )

    # Render translation result (automatically styled as a glassmorphic card via CSS)
    st.text_area(
        "Translation result",
        value=st.session_state.translated,
        height=140,
        disabled=True,
        label_visibility="collapsed",
    )

    st.markdown('<div style="margin-top: 0.8rem;"></div>', unsafe_allow_html=True)
    
    # Render translation action buttons tray (Copy & Listen inline)
    tgt_code = LANGUAGES[st.session_state.tgt_lang]
    render_action_buttons(st.session_state.translated, tgt_code, dark)

# ---- History Section ----

if st.session_state.history:
    st.markdown('<div style="margin-top: 1.5rem;"></div>', unsafe_allow_html=True)
    with st.expander("📜 Translation History"):
        if st.button("🗑️ Clear History", use_container_width=True):
            st.session_state.history = []
            st.rerun()
            
        st.markdown('<div style="margin-top: 0.8rem;"></div>', unsafe_allow_html=True)
        
        for idx, item in enumerate(st.session_state.history):
            col1, col2 = st.columns([8, 2])
            with col1:
                det_badge = f'<span class="history-lang-badge" style="background:#1d122e;color:#d8b4fe;border-color:rgba(139,92,246,0.15)">🔍 Detected: {item["detected"]}</span>' if item['detected'] else ''
                st.markdown(f"""
                <div class="history-card">
                    <div class="history-header">
                        <div class="history-badge-container">
                            <span class="history-lang-badge">{item['src_lang']} → {item['tgt_lang']}</span>
                            {det_badge}
                        </div>
                        <span class="history-time">{item['timestamp']}</span>
                    </div>
                    <div class="history-text-grid">
                        <div>
                            <div class="history-text-title">Source Input</div>
                            <div class="history-text-box">{item['src']}</div>
                        </div>
                        <div>
                            <div class="history-text-title">Translation Result</div>
                            <div class="history-text-box">{item['tgt']}</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            with col2:
                st.markdown('<div style="height: 18px;"></div>', unsafe_allow_html=True)
                if st.button("🔄 Restore", key=f"restore_{idx}", use_container_width=True):
                    st.session_state.source_text_area = item["src"]
                    st.session_state.src_lang = item["src_lang"]
                    st.session_state.tgt_lang = item["tgt_lang"]
                    st.session_state.translated = item["tgt"]
                    st.session_state.detected = item["detected"]
                    st.rerun()
