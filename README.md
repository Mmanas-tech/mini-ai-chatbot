# 🤖 Mini AI Chatbot

A rule-based AI chatbot with intent detection, memory, mood analysis, and a modern web interface – **no external AI APIs required**.

---

## ✨ Features

| Feature              | Description                                              |
| -------------------- | -------------------------------------------------------- |
| 🎯 Intent Detection  | Regex-based keyword matching for 15+ intents             |
| 🧠 Memory System     | Remembers your name, favorite color, and more            |
| 🎭 Mood Detection    | Analyzes sentiment (happy / angry / neutral)             |
| 💬 Dynamic Responses | Varied, mood-aware responses with emojis                 |
| 🌙 Dark/Light Theme  | Toggle between dark and light mode                       |
| 📝 Chat History      | Saved to `chat_history.json`                             |
| ⌨️ Typing Effect     | Realistic typewriter animation in terminal mode          |
| 🔄 Session Memory    | Web app maintains memory across messages per session     |

---

## 📁 Project Structure

```
mini-ai-chatbot/
├── project.py          # Core backend logic (terminal chatbot)
├── app.py              # Flask web server
├── test_project.py     # Pytest test suite (72 tests)
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Chat interface HTML
└── static/
    ├── style.css       # Styling (dark/light themes)
    └── script.js       # Frontend JavaScript
```

---

## 🚀 Getting Started

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run in Terminal

```bash
python project.py
```

### 3. Run as Web App

```bash
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

---

## 🧩 Core Functions

### `analyze_input(user_input)` → `str`
Detects intent from user text using regex patterns.  
Returns: `"greeting"`, `"exit"`, `"joke"`, `"help"`, `"ask_name"`, etc.

### `update_memory(memory, user_input)` → `dict`
Extracts personal info (name, favorite color) from input.

### `detect_sentiment(text)` → `str`
Scores text against positive/negative keyword lists.  
Returns: `"happy"`, `"angry"`, or `"neutral"`.

### `generate_response(intent, memory, mood)` → `str`
Builds a contextual response based on intent, user memory, and mood.

---

## 🧪 Test Coverage

- **72 tests** covering all core functions
- Edge cases: empty input, case insensitivity, false positive filtering
- Mood-based response variation testing
- Memory persistence and overwrite scenarios

---

## 📌 Notes

- **No AI APIs** are used – everything is rule-based
- Works both in **terminal** and as a **web app**
- Clean, modular, and fully testable code
