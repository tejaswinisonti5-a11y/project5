from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

common_passwords = [
    "password",
    "123456",
    "qwerty",
    "admin",
    "letmein",
    "welcome"
]


def check_password_strength(password):
    score = 0
    suggestions = []

    # Length check
    if len(password) >= 8:
        score += 2
    else:
        suggestions.append("Use at least 8 characters")

    # Uppercase check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters (A-Z)")

    # Lowercase check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters (a-z)")

    # Number check
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add numbers (0-9)")

    # Special character check
    if re.search(r"[@#$%^&*!]", password):
        score += 1
    else:
        suggestions.append("Add special characters (@#$%^&*!)")

    # Common password check
    if password.lower() in common_passwords:
        score -= 2
        suggestions.append("Avoid commonly used passwords")

    # Repeated characters
    if re.search(r"(.)\1\1", password):
        score -= 1
        suggestions.append("Avoid repeated characters")

    # Strength level
    if score <= 2:
        strength = "Very Weak"
    elif score <= 4:
        strength = "Weak"
    elif score <= 6:
        strength = "Medium"
    elif score <= 8:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return {
        "strength": strength,
        "score": score,
        "suggestions": suggestions
    }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/check", methods=["POST"])
def check():
    data = request.get_json()

    password = data.get("password", "")

    result = check_password_strength(password)

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)