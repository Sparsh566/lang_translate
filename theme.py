# ============================================================
# Neural Expressive Theme & Custom Widgets — Linguify AI
# ============================================================

import base64
import streamlit as st
import streamlit.components.v1 as components

def get_theme_colors(dark: bool) -> dict:
    """Returns ultra-premium color tokens based on Google's Neural Expressive aesthetic."""
    if dark:
        return {
            "BG": "#030205",                  # Pitch-black OLED
            "BG_GLOW": "#160f29",             # Deep cosmos violet glow mesh
            "BG_SECONDARY": "#13101c",        # Charcoal-obsidian
            "TEXT": "#f0ecf4",                # High-contrast off-white
            "TEXT_MUTED": "#9d8fa9",          # Silver-lavender
            "BORDER": "#2d2643",              # Deep charcoal border
            "ACCENT": "linear-gradient(135deg, #3b82f6 10%, #8b5cf6 50%, #ff758c 90%)",
            "INPUT_BG": "#13101c",            # Fluid dark input structure
            "SIDEBAR_BG": "#090710",
            "ERROR_BG": "#2d161c",
            "ERROR_TEXT": "#fca5a5",
            "ERROR_BORDER": "#ef4444",
            "SUCCESS_BG": "#112217",
            "SUCCESS_TEXT": "#a7f3d0",
            "SUCCESS_BORDER": "#10b981",
            "BADGE_BG": "#1d122e",
            "BADGE_TEXT": "#d8b4fe",
            "LABEL_TEXT": "#9d8fa9",
            "GLASS_BG": "rgba(19, 16, 28, 0.55)",
            "GLASS_BORDER": "rgba(139, 92, 246, 0.35)",
        }
    else:
        return {
            "BG": "#fcfbfe",                  # Alabaster base
            "BG_GLOW": "#f3ebfc",             # Soft peach-lavender glow
            "BG_SECONDARY": "#f3ebfc",
            "TEXT": "#221a2c",                # Deep plum primary text
            "TEXT_MUTED": "#7e6f8a",          # Muted slate-lavender
            "BORDER": "#e3ddeb",              # Soft edge borders
            "ACCENT": "linear-gradient(135deg, #1a73e8 10%, #8b5cf6 50%, #ff758c 90%)",
            "INPUT_BG": "#ffffff",
            "SIDEBAR_BG": "#f6f3fc",
            "ERROR_BG": "#fee2e2",
            "ERROR_TEXT": "#b91c1c",
            "ERROR_BORDER": "#f87171",
            "SUCCESS_BG": "#d1fae5",
            "SUCCESS_TEXT": "#065f46",
            "SUCCESS_BORDER": "#34d399",
            "BADGE_BG": "#f3e8ff",
            "BADGE_TEXT": "#9333ea",
            "LABEL_TEXT": "#7e6f8a",
            "GLASS_BG": "rgba(255, 255, 255, 0.75)",
            "GLASS_BORDER": "rgba(139, 92, 246, 0.2)",
        }


def inject_custom_css(dark: bool, max_chars: int = 5000) -> None:
    """Injects high-fidelity, responsive CSS overrides to match the premium Gemini UI."""
    colors = get_theme_colors(dark)
    
    st.markdown(f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

        /* Global typography */
        html, body, [class*="css"] {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            color: {colors["TEXT"]};
        }}

        /* Main layout container */
        .main .block-container {{
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 820px;
            position: relative;
        }}

        /* Force Neural Expressive dynamic radial mesh background */
        .stApp {{
            background: radial-gradient(120% 120% at 50% 0%, {colors["BG_GLOW"]} 0%, {colors["BG"]} 100%) no-repeat fixed !important;
        }}

        /* Centered Header Area */
        .app-header {{
            text-align: center !important;
            padding: 1.5rem 0 2rem 0 !important;
            margin: 0 auto !important;
            max-width: 680px !important;
        }}
        .brand-container {{
            margin-top: 0.2rem;
            text-align: center !important;
        }}
        .brand-container .brand {{
            font-size: 2.8rem !important;
            font-weight: 800 !important;
            margin: 0 !important;
            letter-spacing: -0.04em !important;
            color: {colors["TEXT"]} !important;  /* Premium solid off-white/deep-plum instead of AI gradient */
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.1) !important;
            text-align: center !important;
            display: inline-block !important;
        }}
        .brand-container .subtitle {{
            color: {colors["TEXT_MUTED"]} !important;
            font-size: 1rem !important;
            margin-top: 0.6rem !important;
            font-weight: 400 !important;
            text-align: center !important;
            line-height: 1.55 !important;
            letter-spacing: 0.01em !important;
        }}

        /* Floating Absolute Theme Switcher */
        .theme-toggle-container {{
            position: absolute !important;
            top: 22px !important;
            right: 15px !important;
            z-index: 999999 !important;
        }}
        .theme-toggle-container div.stButton > button {{
            border-radius: 50% !important;
            width: 44px !important;
            height: 44px !important;
            min-width: 44px !important;
            padding: 0 !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            background-color: {colors["INPUT_BG"]} !important;
            border: 1px solid {colors["BORDER"]} !important;
            color: {colors["TEXT"]} !important;
            font-size: 1.2rem !important;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.25) !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }}
        .theme-toggle-container div.stButton > button:hover {{
            border-color: #8b5cf6 !important;
            transform: scale(1.08) !important;
            box-shadow: 0 0 15px rgba(139, 92, 246, 0.3) !important;
        }}

        /* Character Counter */
        .char-counter {{
            text-align: right;
            font-size: 0.8rem;
            color: {colors["TEXT_MUTED"]};
            margin-top: -0.6rem;
            padding-right: 0.5rem;
            font-weight: 400;
            font-variant-numeric: tabular-nums;
        }}
        .char-counter.limit {{
            color: #ef4444;
            font-weight: 600;
        }}

        /* Detected language badge */
        .detected-badge {{
            display: inline-block;
            background: {colors["BADGE_BG"]};
            color: {colors["BADGE_TEXT"]};
            padding: 0.3rem 0.8rem;
            border-radius: 20px;
            font-size: 0.82rem;
            font-weight: 500;
            margin-top: 0.5rem;
            border: 1px solid rgba(139, 92, 246, 0.2);
        }}

        /* Custom alerts */
        .inline-error {{
            background: {colors["ERROR_BG"]};
            color: {colors["ERROR_TEXT"]};
            padding: 0.75rem 1.2rem;
            border-radius: 16px;
            font-size: 0.9rem;
            border: 1px solid {colors["ERROR_BORDER"]};
            margin: 1rem 0;
            font-weight: 450;
            box-shadow: 0 4px 15px rgba(239, 68, 68, 0.08);
        }}
        .inline-success {{
            background: {colors["SUCCESS_BG"]};
            color: {colors["SUCCESS_TEXT"]};
            padding: 0.75rem 1.2rem;
            border-radius: 16px;
            font-size: 0.9rem;
            border: 1px solid {colors["SUCCESS_BORDER"]};
            margin: 1rem 0;
            font-weight: 450;
            box-shadow: 0 4px 15px rgba(16, 185, 129, 0.08);
        }}

        /* Capsule Dropdown Selectors */
        .stSelectbox > div > div {{
            border-radius: 16px !important;
            border: 1px solid {colors["BORDER"]} !important;
            background-color: {colors["INPUT_BG"]} !important;
            color: {colors["TEXT"]} !important;
            height: 48px !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }}
        .stSelectbox > div > div:hover {{
            border-color: #8b5cf6 !important;
            box-shadow: 0 0 12px rgba(139, 92, 246, 0.15) !important;
        }}
        .stSelectbox label {{
            font-weight: 600 !important;
            color: {colors["LABEL_TEXT"]} !important;
            font-size: 0.8rem !important;
            letter-spacing: 0.04em !important;
            text-transform: uppercase !important;
            margin-bottom: 0.4rem !important;
            padding-left: 0.2rem !important;
        }}

        /* Expansive input text box area */
        .stTextArea textarea {{
            border-radius: 24px !important;
            border: 1px solid {colors["BORDER"]} !important;
            background-color: {colors["INPUT_BG"]} !important;
            color: {colors["TEXT"]} !important;
            font-family: 'Inter', -apple-system, sans-serif !important;
            font-size: 1.05rem !important;
            padding: 1.2rem !important;
            line-height: 1.6 !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
            min-height: 180px !important;
        }}
        .stTextArea textarea:focus {{
            border-color: #8b5cf6 !important;
            box-shadow: 0 0 22px rgba(139, 92, 246, 0.3) !important;
            background-color: {colors["INPUT_BG"]} !important;
        }}
        .stTextArea textarea::placeholder {{
            color: {colors["TEXT_MUTED"]}99 !important;
        }}

        /* Floating capsule Action Button */
        div.stButton > button[type="primary"] {{
            border-radius: 24px !important;
            background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%) !important;
            color: #ffffff !important;
            border: none !important;
            font-weight: 700 !important;
            font-size: 1.05rem !important;
            letter-spacing: 0.03em !important;
            padding: 0.85rem 2.5rem !important;
            box-shadow: 0 4px 20px rgba(168, 85, 247, 0.35) !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
            width: 100% !important;
        }}
        div.stButton > button[type="primary"]:hover {{
            transform: translateY(-2px) !important;
            box-shadow: 0 8px 25px rgba(168, 85, 247, 0.55) !important;
        }}
        div.stButton > button[type="primary"]:active {{
            transform: translateY(0px) !important;
        }}

        /* Beautiful global styling for disabled textarea (translation output card) */
        .stTextArea textarea:disabled,
        .stTextArea div[data-disabled="true"] textarea {{
            background: {colors["GLASS_BG"]} !important;
            backdrop-filter: blur(10px) !important;
            -webkit-backdrop-filter: blur(10px) !important;
            border: 1px solid {colors["GLASS_BORDER"]} !important;
            border-radius: 24px !important;
            color: {colors["TEXT"]} !important;
            -webkit-text-fill-color: {colors["TEXT"]} !important; /* Forces visible off-white / deep plum */
            opacity: 1 !important;
            box-shadow: 0 8px 32px rgba(139, 92, 246, 0.08) !important;
            padding: 1.2rem !important;
            min-height: 140px !important;
            resize: none !important;
            line-height: 1.6 !important;
        }}

        /* Swap button expressive spinning layout */
        .swap-container {{
            display: flex;
            align-items: center;
            justify-content: center;
            padding-top: 1.7rem;
        }}
        .swap-container div.stButton > button {{
            border-radius: 50% !important;
            width: 44px !important;
            height: 44px !important;
            padding: 0 !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            background-color: {colors["INPUT_BG"]} !important;
            border: 1px solid {colors["BORDER"]} !important;
            color: {colors["TEXT"]} !important;
            font-size: 1.2rem !important;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15) !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }}
        .swap-container div.stButton > button:hover {{
            border-color: #8b5cf6 !important;
            color: #8b5cf6 !important;
            transform: rotate(180deg) scale(1.05) !important;
            box-shadow: 0 0 12px rgba(139, 92, 246, 0.2) !important;
        }}

        /* Sidebar styling */
        section[data-testid="stSidebar"] {{
            background: {colors["SIDEBAR_BG"]};
            border-right: 1px solid {colors["BORDER"]};
        }}
        section[data-testid="stSidebar"] .stMarkdown h2 {{
            font-size: 1.05rem;
            color: {colors["TEXT"]};
        }}
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] span {{
            color: {colors["TEXT_MUTED"]} !important;
        }}
        section[data-testid="stSidebar"] div.stButton > button {{
            border-radius: 12px !important;
            border: 1px solid {colors["BORDER"]} !important;
            background-color: {colors["BG_SECONDARY"]} !important;
            color: {colors["TEXT"]} !important;
            font-size: 0.88rem !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }}
        section[data-testid="stSidebar"] div.stButton > button:hover {{
            border-color: #8b5cf6 !important;
            color: #8b5cf6 !important;
        }}

        /* Premium Expander Styling */
        div.stExpander {{
            background: {colors["GLASS_BG"]} !important;
            border: 1px solid {colors["BORDER"]} !important;
            border-radius: 16px !important;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05) !important;
            margin-bottom: 1rem !important;
        }}
        div.stExpander > details {{
            border: none !important;
        }}
        div.stExpander > details > summary {{
            background: transparent !important;
            color: {colors["TEXT"]} !important;
            font-weight: 600 !important;
            font-size: 0.95rem !important;
            padding: 0.8rem 1rem !important;
            border-radius: 16px !important;
        }}
        div.stExpander > details > summary:hover {{
            color: #8b5cf6 !important;
        }}
        div.stExpander > details > div[role="transition"] {{
            padding: 1rem !important;
            background: transparent !important;
            border-top: 1px solid {colors["BORDER"]} !important;
        }}

        /* Custom File Uploader styling */
        [data-testid="stFileUploader"] {{
            background: {colors["BG_SECONDARY"]}bb !important;
            border: 1px dashed {colors["BORDER"]} !important;
            border-radius: 16px !important;
            padding: 0.8rem !important;
            transition: all 0.3s ease !important;
        }}
        [data-testid="stFileUploader"]:hover {{
            border-color: #8b5cf6 !important;
        }}
        [data-testid="stFileUploader"] section {{
            background: transparent !important;
            border: none !important;
            padding: 0.5rem !important;
        }}
        [data-testid="stFileUploader"] section > input + div {{
            color: {colors["TEXT_MUTED"]} !important;
        }}

        /* Translation History Item styling */
        .history-card {{
            background: {colors["BG_SECONDARY"]}88 !important;
            border: 1px solid {colors["BORDER"]} !important;
            border-radius: 16px !important;
            padding: 1rem !important;
            margin-bottom: 0.8rem !important;
            transition: all 0.3s ease !important;
        }}
        .history-card:hover {{
            border-color: rgba(139, 92, 246, 0.4) !important;
            box-shadow: 0 4px 15px rgba(139, 92, 246, 0.08) !important;
            transform: translateY(-1px);
        }}
        .history-header {{
            display: flex !important;
            justify-content: space-between !important;
            align-items: center !important;
            margin-bottom: 0.5rem !important;
        }}
        .history-badge-container {{
            display: flex !important;
            gap: 0.5rem !important;
            align-items: center !important;
        }}
        .history-lang-badge {{
            font-size: 0.72rem !important;
            font-weight: 600 !important;
            padding: 0.2rem 0.6rem !important;
            border-radius: 8px !important;
            background: {colors["BADGE_BG"]} !important;
            color: {colors["BADGE_TEXT"]} !important;
            border: 1px solid rgba(139, 92, 246, 0.15) !important;
        }}
        .history-time {{
            font-size: 0.72rem !important;
            color: {colors["TEXT_MUTED"]} !important;
        }}
        .history-text-grid {{
            display: grid !important;
            grid-template-columns: 1fr 1fr !important;
            gap: 1rem !important;
            margin-top: 0.4rem !important;
        }}
        .history-text-box {{
            font-size: 0.85rem !important;
            line-height: 1.4 !important;
            padding: 0.6rem !important;
            background: rgba(0, 0, 0, 0.15) !important;
            border-radius: 8px !important;
            border: 1px solid rgba(255, 255, 255, 0.03) !important;
            min-height: 40px !important;
            word-break: break-word !important;
        }}
        .history-text-title {{
            font-size: 0.7rem !important;
            text-transform: uppercase !important;
            letter-spacing: 0.05em !important;
            color: {colors["TEXT_MUTED"]} !important;
            margin-bottom: 0.2rem !important;
        }}

        /* Global markdown override colors */
        .stMarkdown p, .stMarkdown span, .stMarkdown li {{
            color: {colors["TEXT"]};
        }}
        .stMarkdown hr {{
            border-color: {colors["BORDER"]};
        }}

        /* Hide Streamlit components chrome */
        #MainMenu {{visibility: hidden;}}
        footer {{visibility: hidden;}}
        header {{visibility: hidden;}}
    </style>
    """, unsafe_allow_html=True)


def render_action_buttons(text: str, target_lang_code: str, dark: bool) -> None:
    """Renders dual premium copy and speech action buttons side-by-side."""
    encoded = base64.b64encode(text.encode("utf-8")).decode("utf-8")
    theme_class = "" if dark else "light-theme"
    
    # Color tokens
    success_color = "#10b981"
    btn_bg = "linear-gradient(135deg, #6366f1 0%, #a855f7 100%)"
    
    components.html(f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{
                margin: 0;
                padding: 0;
                overflow: hidden;
                background: transparent;
                display: flex;
                gap: 12px;
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            }}
            .action-btn {{
                border: none;
                padding: 10px 22px;
                border-radius: 20px;
                cursor: pointer;
                font-size: 13px;
                font-weight: 600;
                letter-spacing: 0.02em;
                transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
                color: #ffffff;
                display: inline-flex;
                align-items: center;
                justify-content: center;
                gap: 6px;
                outline: none;
                height: 38px;
                box-sizing: border-box;
            }}
            #copyBtn {{
                background: {btn_bg};
                box-shadow: 0 4px 15px rgba(168, 85, 247, 0.2);
            }}
            #copyBtn:hover {{
                transform: translateY(-1px);
                box-shadow: 0 6px 20px rgba(168, 85, 247, 0.35);
            }}
            #speakBtn {{
                background: rgba(139, 92, 246, 0.12);
                border: 1px solid rgba(139, 92, 246, 0.3);
                color: #d8b4fe;
                box-shadow: 0 4px 15px rgba(139, 92, 246, 0.05);
            }}
            #speakBtn:hover {{
                background: rgba(139, 92, 246, 0.22);
                border-color: rgba(139, 92, 246, 0.55);
                transform: translateY(-1px);
                box-shadow: 0 6px 20px rgba(139, 92, 246, 0.18);
            }}
            
            /* Light theme adjustments */
            body.light-theme #speakBtn {{
                background: rgba(139, 92, 246, 0.07);
                border: 1px solid rgba(139, 92, 246, 0.22);
                color: #7e22ce;
                box-shadow: none;
            }}
            body.light-theme #speakBtn:hover {{
                background: rgba(139, 92, 246, 0.14);
                border-color: rgba(139, 92, 246, 0.45);
            }}
        </style>
        <script>
            let currentUtterance = null;

            function copyToClipboard() {{
                const text = atob('{encoded}');
                navigator.clipboard.writeText(text).then(() => {{
                    const btn = document.getElementById('copyBtn');
                    btn.innerHTML = '✓&nbsp; Copied!';
                    btn.style.background = '{success_color}';
                    btn.style.boxShadow = '0 4px 15px rgba(16, 185, 129, 0.3)';
                    setTimeout(() => {{
                        btn.innerHTML = '📋&nbsp; Copy to Clipboard';
                        btn.style.background = '{btn_bg}';
                        btn.style.boxShadow = '0 4px 15px rgba(168, 85, 247, 0.2)';
                    }}, 2000);
                }});
            }}

            function toggleSpeech() {{
                const speakBtn = document.getElementById('speakBtn');
                const text = atob('{encoded}');
                
                if (window.speechSynthesis.speaking) {{
                    window.speechSynthesis.cancel();
                    speakBtn.innerHTML = '🔊&nbsp; Listen';
                    return;
                }}

                currentUtterance = new SpeechSynthesisUtterance(text);
                currentUtterance.lang = '{target_lang_code}';
                
                currentUtterance.onend = function() {{
                    speakBtn.innerHTML = '🔊&nbsp; Listen';
                }};
                
                currentUtterance.onerror = function() {{
                    speakBtn.innerHTML = '🔊&nbsp; Listen';
                }};

                speakBtn.innerHTML = '⏹&nbsp; Stop';
                window.speechSynthesis.speak(currentUtterance);
            }}

            // Stop speech if page is unloaded or reloaded
            window.addEventListener('beforeunload', () => {{
                window.speechSynthesis.cancel();
            }});
        </script>
    </head>
    <body class="{theme_class}">
        <button id="copyBtn" class="action-btn" onclick="copyToClipboard()">📋&nbsp; Copy to Clipboard</button>
        <button id="speakBtn" class="action-btn" onclick="toggleSpeech()">🔊&nbsp; Listen</button>
    </body>
    </html>
    """, height=44)
