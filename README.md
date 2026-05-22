# ✦ Linguify

A production-grade language translation web app built with **Streamlit** and **Google Translator** (via `deep-translator`). No API keys or external billing configurations required.

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-FF4B4B?logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **90+ Languages** | Translate between 90+ languages with auto-detection |
| **Interactive Dark Mode** | Dynamic light/dark theme switcher located directly in the header |
| **Modular Architecture** | Hand-crafted modular codebase separating configuration, utilities, and UI layout |
| **Translation History Log** | Collapsible glassmorphic log with a one-click "Restore" to re-populate and re-run past inputs |
| **Audio Text-to-Speech** | Premium browser-native "Listen" button with full play/stop capability across all target languages |
| **Import from File** | Import `.txt` files directly into the source text area using a drag-and-drop file uploader |
| **Live Character Counter** | Real-time count with 5,000 character limit |
| **Swap Languages** | One-click ⇄ button to flip languages (supports smart auto-detect swapping) |
| **Auto Detect** | Identifies the source language automatically with a custom detection badge |
| **Copy to Clipboard** | One-click copy with dynamic CSS animations and confirmation text |
| **Error Handling** | Beautiful inline alert messages for empty input, same-language, or connection errors |
| **GitHub Sync** | Sidebar button to automatically stage, commit, and push changes to remote repository |

---

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- Git (for the GitHub push feature)

### Setup & Run

```bash
# Clone the repository
git clone https://github.com/Sparsh566/lang_translate.git
cd lang_translate

# Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows

# Install dependencies
pip install -r requirements.txt

# Run the app (using python module mapping to bypass PATH issues)
python -m streamlit run app.py
```

The app will automatically open in your default browser at `http://localhost:8501`.

---

## 📁 Project Structure

Linguify AI uses a clean, highly consolidated modular structure at the workspace root:

```
lang_translate/
├── .streamlit/
│   └── config.toml         # Streamlit internal preferences (port, theme, etc.)
├── app.py                  # Main driver layout and Streamlit UI coordinator
├── theme.py                # Ultra-premium CSS aesthetics, color tokens, and Action Tray UI (copy/speech)
├── translator.py           # Translation engine (90+ languages), auto-detect, and GitHub sync logic
├── test_advanced.py        # Automated unit tests checking translation core cases
├── project_status.txt      # Project tracking and status log
├── requirements.txt        # Python dependency packages
└── README.md               # Comprehensive developer documentation
```

---

## 🛠 Tech Stack

- **Frontend**: Streamlit styled with custom Vanilla CSS (Material-inspired glassmorphism)
- **Speech & Audio**: Browser-native HTML5 Web Speech Synthesis API
- **Translation Engine**: `deep-translator` — GoogleTranslator backend
- **Language Detection**: `langdetect`
- **Git Automation**: `gitpython`

---

## 📋 Roadmap

- [x] Core translation with 90+ languages
- [x] Auto-detect source language
- [x] Dynamic Copy-to-Clipboard widget
- [x] GitHub push integration
- [x] Interactive Dark Mode theme toggle
- [x] Clean modular architecture refactoring
- [x] Translation history (session-based)
- [x] Text-to-speech output (read translations aloud browser-natively)
- [x] File upload translation (.txt import)
- [ ] Export translations as .txt / .pdf
- [ ] PDF/DOCX Document Translation
- [ ] Batch translation


---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

This project is licensed under the MIT License.
