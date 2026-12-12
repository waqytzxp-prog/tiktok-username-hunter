
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/check", methods=["POST"])
def check_username():
    data = request.get_json(silent=True) or {}
    username = data.get("username", "").strip()

    if not username:
        return jsonify({
            "status": "error",
            "message": "Username is required"
        }), 400

    return jsonify({
        "username": username,
        "status": "unknown",
        "message": "Verification is not configured yet"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
