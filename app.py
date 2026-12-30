from flask import Flask, render_template, request, jsonify
from game import create_introduction

app = Flask(__name__)

@app.route("/")

def home():
    return render_template("index.html")

@app.route("/start", methods=["POST"])

def start_game():
    data = request.get_json()

    name = data.get("name", "").strip()
    town = data.get("town", "").strip()

    try:
        age = int(data.get("age"))
    except (ValueError, TypeError):
        return jsonify({"error": "Please enter a valid age."}), 400

    if not name or not town:
        return jsonify({"error": "Please enter your name and town."}), 400

    if age < 1 or age > 100:
        return jsonify({"error": "Please enter a valid age."}), 400

    dialogue = create_introduction(name, age, town)

    return jsonify({"dialogue": dialogue})

if __name__ == "__main__":
    app.run(debug=True)