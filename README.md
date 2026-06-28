# Sentiment Analyzer — Flask Web App

A beginner-friendly Python web app that analyzes the sentiment of product reviews using TextBlob.
Built with Flask, deployed on Render.com.

## What it does

- User enters any text (e.g. a product review)
- App classifies it as **Positive**, **Negative**, or **Neutral**
- Shows a sentiment score bar (0% = very negative, 100% = very positive)

## Tech Stack

- **Python 3** — core language
- **Flask** — web framework
- **TextBlob** — NLP library for sentiment analysis
- **HTML/CSS** — frontend (inside `templates/index.html`)
- **Render.com** — deployment (free tier)

## Project Structure

```
sentiment_app/
├── app.py               ← Flask app + sentiment logic
├── requirements.txt     ← Python packages
├── Procfile             ← Render.com deployment config
├── README.md            ← This file
└── templates/
    └── index.html       ← UI (HTML + CSS)
```

## How to Run Locally

### Step 1: Install packages
```bash
pip install -r requirements.txt
python -m textblob.download_corpora
```

### Step 2: Run the app
```bash
python app.py
```

### Step 3: Open in browser
Visit: `http://127.0.0.1:5000`

## How to Deploy on Render.com

1. Push this project to GitHub (create a new repo)
2. Go to [render.com](https://render.com) → New → Web Service
3. Connect your GitHub repo
4. Set:
   - **Build Command:** `pip install -r requirements.txt && python -m textblob.download_corpora`
   - **Start Command:** `gunicorn app:app`
5. Click Deploy — Render gives you a live public URL!

## Interview Talking Points

- "I built a sentiment analysis tool using Python's TextBlob library and Flask"
- "The app classifies user reviews as positive, negative, or neutral using polarity scoring"
- "I deployed it on Render.com so it has a live public URL"
- "TextBlob's polarity score ranges from -1 to +1; I mapped it to a percentage for display"

## Author

Rithika S M
B.E,CSE
 Bannari Amman Institute of Technology
