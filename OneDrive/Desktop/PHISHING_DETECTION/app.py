from flask import Flask, render_template, request

app = Flask(__name__)

def calculate_risk(url):
    score = 0
    reasons = []

    # HTTPS Check
    if not url.startswith("https"):
        score += 20
        reasons.append("Website is not using HTTPS")

    # URL Length Check
    if len(url) > 30:
        score += 15
        reasons.append("URL is unusually long")

    # @ Symbol Check
    if "@" in url:
        score += 25
        reasons.append("Contains @ symbol")

    # Hyphen Check
    if "-" in url:
        score += 10
        reasons.append("Contains hyphen (-)")

    # Too Many Dots
    if url.count(".") > 3:
        score += 15
        reasons.append("Too many subdomains")

    # Suspicious Keywords
    suspicious_words = [
        "login",
        "verify",
        "update",
        "secure",
        "bank",
        "account",
        "paypal",
        "free",
        "gift"
    ]

    for word in suspicious_words:
        if word in url.lower():
            score += 15
            reasons.append(f"Suspicious keyword found: {word}")

    # Limit score to 100
    if score > 100:
        score = 100

    return score, reasons


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        url = request.form["url"]

        risk_score, reasons = calculate_risk(url)

        if risk_score >= 50:
            result = "⚠️ Phishing Website"
        else:
            result = "✅ Legitimate Website"

        return render_template(
            "result.html",
            url=url,
            result=result,
            risk_score=risk_score,
            reasons=reasons
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)