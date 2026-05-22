# ============================================================
# Translation, Language Detection & Git Sync Engine — Linguify AI
# ============================================================

import os
from datetime import datetime
from deep_translator import GoogleTranslator

try:
    import git
except ImportError:
    pass

# ---- Languages Dataset Mappings ----

LANGUAGES = {
    "Auto Detect": "auto",
    "Afrikaans": "af",
    "Albanian": "sq",
    "Amharic": "am",
    "Arabic": "ar",
    "Armenian": "hy",
    "Azerbaijani": "az",
    "Basque": "eu",
    "Belarusian": "be",
    "Bengali": "bn",
    "Bosnian": "bs",
    "Bulgarian": "bg",
    "Catalan": "ca",
    "Chinese (Simplified)": "zh-CN",
    "Chinese (Traditional)": "zh-TW",
    "Croatian": "hr",
    "Czech": "cs",
    "Danish": "da",
    "Dutch": "nl",
    "English": "en",
    "Esperanto": "eo",
    "Estonian": "et",
    "Filipino": "tl",
    "Finnish": "fi",
    "French": "fr",
    "Galician": "gl",
    "Georgian": "ka",
    "German": "de",
    "Greek": "el",
    "Gujarati": "gu",
    "Haitian Creole": "ht",
    "Hausa": "ha",
    "Hebrew": "he",
    "Hindi": "hi",
    "Hungarian": "hu",
    "Icelandic": "is",
    "Igbo": "ig",
    "Indonesian": "id",
    "Irish": "ga",
    "Italian": "it",
    "Japanese": "ja",
    "Javanese": "jw",
    "Kannada": "kn",
    "Kazakh": "kk",
    "Khmer": "km",
    "Korean": "ko",
    "Kurdish (Kurmanji)": "ku",
    "Lao": "lo",
    "Latin": "la",
    "Latvian": "lv",
    "Lithuanian": "lt",
    "Macedonian": "mk",
    "Malay": "ms",
    "Malayalam": "ml",
    "Maltese": "mt",
    "Maori": "mi",
    "Marathi": "mr",
    "Mongolian": "mn",
    "Myanmar (Burmese)": "my",
    "Nepali": "ne",
    "Norwegian": "no",
    "Odia (Oriya)": "or",
    "Pashto": "ps",
    "Persian": "fa",
    "Polish": "pl",
    "Portuguese": "pt",
    "Punjabi": "pa",
    "Romanian": "ro",
    "Russian": "ru",
    "Samoan": "sm",
    "Scots Gaelic": "gd",
    "Serbian": "sr",
    "Sesotho": "st",
    "Shona": "sn",
    "Sindhi": "sd",
    "Sinhala": "si",
    "Slovak": "sk",
    "Slovenian": "sl",
    "Somali": "so",
    "Spanish": "es",
    "Sundanese": "su",
    "Swahili": "sw",
    "Swedish": "sv",
    "Tajik": "tg",
    "Tamil": "ta",
    "Tatar": "tt",
    "Telugu": "te",
    "Thai": "th",
    "Turkish": "tr",
    "Turkmen": "tk",
    "Ukrainian": "uk",
    "Urdu": "ur",
    "Uyghur": "ug",
    "Uzbek": "uz",
    "Vietnamese": "vi",
    "Welsh": "cy",
    "Xhosa": "xh",
    "Yiddish": "yi",
    "Yoruba": "yo",
    "Zulu": "zu",
}

LANG_NAMES = list(LANGUAGES.keys())
TARGET_LANGS = [l for l in LANG_NAMES if l != "Auto Detect"]

# ---- Translation Functions ----

def translate_text(text: str, source_code: str, target_code: str) -> str:
    """Translates the given text from source_code language to target_code language."""
    translator = GoogleTranslator(source=source_code, target=target_code)
    return translator.translate(text)


def detect_language(text: str) -> str | None:
    """Detects the language of the given text and returns its human-readable name."""
    try:
        from langdetect import detect
        code = detect(text)
        # Create map of iso code to language name
        code_to_name = {v: k for k, v in LANGUAGES.items() if v != "auto"}
        return code_to_name.get(code, code)
    except Exception:
        return None

# ---- Git Push Synchronization Engine ----

def run_github_push() -> tuple[bool, str]:
    """Stages all changes in the current workspace, commits, and pushes to remote origin."""
    try:
        repo_dir = os.path.dirname(os.path.abspath(__file__))
        repo = git.Repo(repo_dir)
        
        if not repo.is_dirty(untracked_files=True):
            return True, "Nothing to commit — working tree is clean."
            
        repo.git.add(A=True)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        commit_msg = f"Update: {timestamp}"
        repo.index.commit(commit_msg)
        
        origin = repo.remote(name="origin")
        origin.push()
        return True, f"Pushed successfully — {commit_msg}"
        
    except git.InvalidGitRepositoryError:
        return False, "Not a valid git repository. Run 'git init' first."
    except ValueError:
        return False, "No remote named 'origin' found. Add one with 'git remote add origin <url>'."
    except Exception as e:
        return False, f"Git action failed: {str(e)}"
