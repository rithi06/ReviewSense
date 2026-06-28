# Sentiment Analyzer — Flask Web App

A beginner-friendly Python web app that analyzes the sentiment of product reviews using TextBlob.
Built with Flask, deployed on Render.com.

# ReviewSense — Sentiment Analyzer

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Click%20Here-brightgreen)](https://reviewsense-8q12.onrender.com)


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

## Author

Rithika S M
B.E,CSE
 Bannari Amman Institute of Technology
