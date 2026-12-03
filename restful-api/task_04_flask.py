#!/usr/bin/python3
"""set up flask app and run a development server"""

from flask import Flask, jsonify, request
users = {}

app = Flask(__name__)


@app.route("/")
def home():
    """Return the welcome message."""
    return "Welcome to the Flask API!"


@app.route("/status")
def status():
    """Return the API status."""
    return "OK"


@app.route("/data")
def get_data():
    """Return all usernames."""
    return jsonify(list(users))


@app.route("/users/<username>")
def get_user(username):
    """Return one user by username."""
    if username not in users:
        return jsonify({"error": "User not found"}), 404
    return jsonify(users[username])


@app.route("/add_user", methods=["POST"])
def add_user():
    """Add a user from a JSON request."""
    user = request.get_json(silent=True)
    if not isinstance(user, dict):
        return jsonify({"error": "Invalid JSON"}), 400
    username = user.get("username")
    if not username:
        return jsonify({"error": "Username is required"}), 400
    if username in users:
        return jsonify({"error": "Username already exists"}), 409

    users[username] = user
    return jsonify({"message": "User added", "user": user}), 201


if __name__ == "__main__":
    app.run()
