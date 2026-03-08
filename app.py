#!/usr/bin/env python3
import os
from flask import Flask, request, jsonify, send_from_directory
from dotenv import load_dotenv
import google.generativeai as genai
from chatbot import handle_response

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("No API key found. Put GEMINI_API_KEY in .env")

genai.configure(api_key=API_KEY)

MODEL_NAME = "gemini-2.5-flash"
model = genai.GenerativeModel(MODEL_NAME)



app = Flask(__name__, static_folder="static", static_url_path="/static")

# In-memory sessions per user (uid -> chat_session)
# NOTE: resets if server restarts.
user_sessions = {}

def get_user_chat_session(uid: str):
    if uid not in user_sessions:
        user_sessions[uid] = model.start_chat(history=[
            {"role": "user", "parts": [SYSTEM_PROMPT]}
        ])
    return user_sessions[uid]

# ---------- Page routes ----------
@app.get("/")
def home():
    return send_from_directory(app.static_folder, "login.html")

@app.get("/login")
def login_page():
    return send_from_directory(app.static_folder, "login.html")

@app.get("/signup")
def signup_page():
    return send_from_directory(app.static_folder, "signup.html")

@app.get("/chat")
def chat_page():
    return send_from_directory(app.static_folder, "chat.html")



@app.post("/api/chat")
def api_chat():
    data = request.get_json(force=True)

    uid = (data.get("uid") or "").strip()
    message = (data.get("message") or "").strip()
    
    if not uid:
        return jsonify({"error": "Missing uid (user not logged in)."}), 400
    if not message:
        return jsonify({"error": "Empty message"}), 400

    try:
        response = handle_response(message)
        return jsonify({"reply": response})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5004, debug=True)