"""
Mini AI Chatbot - Flask Web Application
=========================================
Serves a clean chat interface and handles chatbot interactions
via a REST API endpoint.
"""

from flask import Flask, render_template, request, jsonify, session
from datetime import datetime
import os

from project import (
    analyze_input,
    detect_sentiment,
    update_memory,
    generate_response,
    create_memory,
)

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Global memory store (keyed by session in production;
# here we use a simple global for simplicity)
chatbot_memories = {}


def get_memory(session_id: str) -> dict:
    """Retrieve or create memory for a given session."""
    if session_id not in chatbot_memories:
        chatbot_memories[session_id] = create_memory()
    return chatbot_memories[session_id]


@app.route("/")
def index():
    """Render the main chat interface."""
    # Assign a session ID if not present
    if "session_id" not in session:
        session["session_id"] = os.urandom(16).hex()
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    """
    Handle chat messages via POST request.

    Accepts JSON: { "message": "user text" }
    Returns JSON: { "response": "bot text", "intent": "...", "mood": "..." }
    """
    data = request.get_json()

    if not data or "message" not in data:
        return jsonify({"error": "No message provided"}), 400

    user_message = data["message"].strip()
    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    # Get or create session
    if "session_id" not in session:
        session["session_id"] = os.urandom(16).hex()

    session_id = session["session_id"]
    memory = get_memory(session_id)

    # Process message through chatbot pipeline
    intent = analyze_input(user_message)
    mood = detect_sentiment(user_message)

    previous_name = memory.get("name")
    update_memory(memory, user_message)

    # If name was just set, adjust intent
    if memory.get("name") and memory["name"] != previous_name:
        intent = "unknown"

    response = generate_response(intent, memory, mood)

    return jsonify({
        "response": response,
        "intent": intent,
        "mood": mood,
        "name": memory.get("name"),
        "timestamp": datetime.now().strftime("%I:%M %p"),
    })


@app.route("/reset", methods=["POST"])
def reset():
    """Reset the chatbot memory for the current session."""
    if "session_id" in session:
        session_id = session["session_id"]
        if session_id in chatbot_memories:
            del chatbot_memories[session_id]
    return jsonify({"status": "reset", "message": "Memory cleared! Let's start fresh. 🔄"})


if __name__ == "__main__":
    print("\n🤖 Mini AI Chatbot Web Server")
    print("=" * 40)
    print("Open http://127.0.0.1:5000 in your browser\n")
    app.run(debug=True, port=5000)
