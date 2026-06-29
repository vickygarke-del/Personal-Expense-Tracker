# 💰 Personal Expense Tracker

A Streamlit web app to track personal income and expenses.

---

## 🚀 Deploy on Streamlit Cloud (Free) — 5 Steps

1. **Push this project to GitHub**
   - Create a new repo (e.g. `expense-tracker`) on [github.com](https://github.com)
   - Upload all files: `app.py`, `requirements.txt`, `.streamlit/config.toml`

2. **Go to Streamlit Cloud**
   - Visit [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account

3. **Click "New app"**
   - Repository: your GitHub repo
   - Branch: `main`
   - Main file path: `app.py`

4. **Click "Deploy!"**
   - Streamlit installs dependencies and launches your app automatically

5. **Share your link**
   - You'll get a public URL like: `https://your-name-expense-tracker.streamlit.app`

---

## 💻 Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

---

## 📁 Project Structure

```
expense_tracker/
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── .streamlit/
│   └── config.toml           # Theme and server settings
└── README.md
```

## Features
- Add income and expense transactions
- Filter transaction history by type and category
- Summary with KPI metrics (income / expenses / balance)
- Category-wise bar chart and breakdown table
- Income source breakdown
