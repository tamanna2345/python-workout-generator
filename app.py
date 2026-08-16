from flask import Flask, render_template, request, jsonify
from workout_generator import generate_workout
app = Flask(__name__)


# ============================
# HOME PAGE
# ============================

@app.route("/")
def home():
    return render_template("index.html")


# ============================
# WORKOUT GENERATOR
# ============================



# ============================
# CHAT ROUTE
# ============================

@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_message = data.get("message", "")

    response = generate_workout(user_message)

    return jsonify({
        "response": response
    })


# ============================
# RUN APP
# ============================

if __name__ == "__main__":
    app.run(debug=True)