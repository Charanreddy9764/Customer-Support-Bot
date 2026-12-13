# 🤖 AI-Powered Customer Support Bot

An intelligent customer support chatbot built using Python, Streamlit, Groq AI, and SQLite.

This project helps customers get answers to common questions, track orders, understand payment and refund processes, and submit feedback.

## ✨ Features

- AI-powered customer chatbot using Groq.
- Quick reply suggestions.
- Clear chat functionality.
- Personalized customer greetings.
- FAQ search.
- Order status tracking.
- Payment assistance.
- Refund guidance.
- Product information.
- Customer feedback submission.
- Customer feedback dashboard.
- Order status dashboard.
- CSV export for feedback and orders.
- SQLite database for persistent data storage.

## 🛠️ Technologies Used

- Python
- Streamlit
- Groq AI
- SQLite
- Pandas

## 📁 Project Structure

```text
Customer-Support-Bot/
├── app.py
├── database.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Charanreddy9764/Customer-Support-Bot.git
```

### 2. Open the project folder

```bash
cd Customer-Support-Bot
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Groq API key

Create a `.streamlit` folder and a `secrets.toml` file inside it.

Add your own API key:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Never upload your API key to GitHub.

### 7. Run the application

```bash
streamlit run app.py
```

## 🎯 Project Objective

To simplify customer support through automated conversations, order tracking, feedback collection, and organized customer information.

## 👨‍💻 Developer

**Sri Charan**

Third-Year Computer Science Engineering Student
