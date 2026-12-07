
# 🤖 AI Chatbot

An AI-powered chatbot built using **Streamlit, FastAPI, and Google Gemini API**.

Ask questions and get AI-generated answers through a simple, user-friendly interface.

---

## ✨ Features

- 🤖 AI-powered question answering
- ⚡ FastAPI backend integration
- 💬 Simple Streamlit frontend
- 🎨 Dark mode interface
- 🔄 Real-time API communication
- 📦 Separate frontend and backend environments

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Streamlit | Frontend |
| FastAPI | Backend |
| Gemini API | AI Responses |
| Requests | API Communication |

---

## 📂 Project Structure

```text
AI-Chatbot/
│
├── frontend/
│   ├── app.py
│   └── requirements.txt
│
├── backend/
│   ├── main.py
│   └── requirements.txt
│
├── .streamlit/
│   └── config.toml
│
├── .gitignore
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone Repository

```bash
git https://github.com/al-anam-projects/ai_projects.git
cd ai_projects
cd project_01_ai_text_qa
```

### 2. Setup Backend

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

### Start FastAPI

```bash
uvicorn main:app --reload
```

Backend URL:

`http://127.0.0.1:8000`

### 3. Setup Frontend

Open a new terminal.

```bash
cd frontend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

### Start Streamlit

```bash
streamlit run app.py
```

---

## 🔐 API Configuration

Configure your Gemini API key securely using environment variables or a local secrets file.

**Important:** Never upload API keys, passwords, or secret credentials to GitHub.

---

## 🚀 How It Works

1. User enters a question in Streamlit.
2. Streamlit sends the question to FastAPI using a POST request.
3. FastAPI processes the question using Gemini API.
4. Gemini generates an AI response.
5. FastAPI returns the answer as JSON.
6. Streamlit displays the AI answer.

---

## 👨‍💻 Author

MOHAMMED ZAHEER HUSSAIN M

---

⭐ If you like this project, consider giving it a star!
