from flask import Flask, render_template, request
from textblob import TextBlob

app = Flask(__name__)

def analyze_sentiment(text):
    """
    Uses TextBlob to analyze sentiment.
    Returns: label (Positive/Negative/Neutral), score, and emoji
    """
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity  # Range: -1.0 (negative) to +1.0 (positive)

    if polarity > 0.1:
        label = "Positive"
        emoji = "😊"
        color = "positive"
    elif polarity < -0.1:
        label = "Negative"
        emoji = "😞"
        color = "negative"
    else:
        label = "Neutral"
        emoji = "😐"
        color = "neutral"

    # Convert score to percentage for display (0% to 100%)
    score_percent = round((polarity + 1) / 2 * 100, 1)

    return {
        "label": label,
        "emoji": emoji,
        "color": color,
        "score": score_percent,
        "raw_score": round(polarity, 3)
    }


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    user_text = ""

    if request.method == "POST":
        user_text = request.form.get("review_text", "").strip()
        if user_text:
            result = analyze_sentiment(user_text)

    return render_template("index.html", result=result, user_text=user_text)


if __name__ == "__main__":
    app.run(debug=True)
