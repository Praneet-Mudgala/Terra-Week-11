from flask import Flask, render_template, request, jsonify
from game import game_action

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

    result = game_action("start_game", {
        "name": name,
        "age": age,
        "town": town
    })

    return jsonify(result)

@app.route("/locations")
def get_location_list():
    result = game_action("get_locations")
    return jsonify(result)

@app.route("/enter_location", methods=["POST"])
def enter_location():
    data = request.get_json()
    result = game_action("enter_location", data)

    if "error" in result:
        return jsonify(result), 400

    return jsonify(result)

@app.route("/inspect_object", methods=["POST"])
def inspect_object():
    data = request.get_json()
    result = game_action("inspect_object", data)

    if "error" in result:
        return jsonify(result), 400

    return jsonify(result)

@app.route("/get_characters", methods=["POST"])
def get_characters():
    data = request.get_json()
    result = game_action("get_characters", data)
    return jsonify(result)

@app.route("/talk_to_character", methods=["POST"])
def talk_to_character():
    data = request.get_json()
    result = game_action("talk_to_character", data)

    if "error" in result:
        return jsonify(result), 400

    return jsonify(result)

@app.route("/collect_character_clue", methods=["POST"])
def collect_character_clue():
    data = request.get_json()
    result = game_action("collect_character_clue", data)

    if "error" in result:
        return jsonify(result), 400

    return jsonify(result)

@app.route("/present_evidence", methods=["POST"])
def present_evidence():
    data = request.get_json()
    result = game_action("present_evidence", data)

    if "error" in result:
        return jsonify(result), 400

    return jsonify(result)

@app.route("/prove_it", methods=["POST"])
def prove_it():
    data = request.get_json()
    result = game_action("prove_it", data)

    if "error" in result:
        return jsonify(result), 400

    return jsonify(result)

@app.route("/enter_house", methods=["POST"])
def enter_house():
    result = game_action("enter_house")

    if "error" in result:
        return jsonify(result), 400

    return jsonify(result)

@app.route("/enter_basement", methods=["POST"])
def enter_basement():
    result = game_action("enter_basement")

    if "error" in result:
        return jsonify(result), 400

    return jsonify(result)

@app.route("/get_clues")
def get_clues():
    result = game_action("get_clues")
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)

