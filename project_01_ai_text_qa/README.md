🤖 AI Chatbot

A simple AI-powered chatbot built using Streamlit, FastAPI, and Gemini API.

🚀 Technologies Used
Python
Streamlit (Frontend)
FastAPI (Backend)
Gemini API
Requests
Git and GitHub
📁 Project Structure
text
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

⚙️ Installation
1. Clone the repository
bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Chatbot

2. Run Backend (FastAPI)
bash
cd backend

python -m venv venv


Activate environment:

Windows:

bash
venv\Scripts\activate


Install dependencies:

bash
pip install -r requirements.txt


Start FastAPI:

bash
uvicorn main:app --reload


Backend URL: http://127.0.0.1:8000

3. Run Frontend (Streamlit)

Open another terminal:

bash
cd frontend

python -m venv venv


Activate environment:

Windows:

bash
venv\Scripts\activate


Install dependencies:

bash
pip install -r requirements.txt


Start Streamlit:

bash
streamlit run app.py

✨ Features
User question input
FastAPI backend integration
Gemini AI-powered answers
AI response display
Dark theme interface
🔐 API Configuration

Configure your Gemini API key securely using environment variables. Never upload API keys or secrets to GitHub.

👨‍💻 Author

Your Name