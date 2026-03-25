# ⚖️ Autonomous Legal Research Agent

## 🚀 Overview

This project is a **production-level Autonomous Legal Research Agent** built using **Django and Google Gemini API**.
It can understand legal queries, perform multi-step reasoning, use legal knowledge tools, and generate structured responses in real-time.

---

## ✨ Key Features

* 🤖 Autonomous AI reasoning (multi-step decision making)
* ⚡ Real-time streaming responses (like ChatGPT)
* 🧠 Chat memory (context-aware conversation)
* 📚 Legal knowledge tool integration
* 📝 Structured Markdown-based answers
* 🎤 Voice input support
* 🌗 Dark/Light mode UI
* 💬 ChatGPT-like modern interface

---

## 🛠️ Tech Stack

* **Backend:** Django, Django REST Framework
* **AI Model:** Google Gemini API
* **Frontend:** HTML, CSS, JavaScript
* **Database:** SQLite
* **Version Control:** Git & GitHub

---

## 🧠 How It Works (Architecture)

1. User enters a legal query
2. Backend receives request via REST API
3. Agent performs:

   * Query understanding
   * Legal context retrieval (tool usage)
   * Multi-step reasoning
4. Gemini API generates response
5. Response is streamed back to UI
6. UI renders formatted Markdown output

---

## ⚡ Installation & Setup

```bash
# Clone repository
git clone https://github.com/1gurucharan/legal-ai-agent.git

# Navigate into project
cd legal-ai-agent

# Create virtual environment
python -m venv venv

# Activate environment
venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Run server
python manage.py runserver
```

---

## 🔐 Environment Variables

Create a `.env` file in root directory:

```
GEMINI_API_KEY=your_api_key_here
```

---

## 📸 Features Preview

* Chat-based UI
* Streaming AI responses
* Legal structured answers
* Voice input

---

## 🚧 Future Improvements

* 🔥 RAG (Vector Database integration)
* 🌐 Real-time web search tool
* 👥 Multi-user chat system
* ⚡ WebSocket-based streaming
* 📄 PDF legal document analyzer

---

## 👨‍💻 Author

**Gurucharan Lovanshi**

---

## 📜 License

This project is licensed under the **MIT License**.
