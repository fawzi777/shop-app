import json
import os
import socket
import urllib.request
from flask import Flask, jsonify

app = Flask(__name__)

STORE_NAME = os.environ.get("STORE_NAME", "Shop App")
APP_VERSION = os.environ.get("APP_VERSION", "3.1")
REVIEWS_URL = os.environ.get("REVIEWS_URL", "")

@app.route("/health")
def health():
    return jsonify({"service": "web", "status": "ok"})

@app.route("/")
def index():
    reviews_text = "Reviews are not available right now."
    if REVIEWS_URL:
        try:
            with urllib.request.urlopen(f"{REVIEWS_URL}/api/reviews", timeout=2) as resp:
                data = json.loads(resp.read().decode())
                reviews_text = f"Reviews ({len(data)})"
        except Exception:
            reviews_text = "Reviews are not available right now."

    hostname = socket.gethostname()
    return f"""
    <h1>Welcome to {STORE_NAME}</h1>
    <p>Free delivery on orders over 200 ILS.</p>
    <p>Version: {APP_VERSION}</p>
    <p>container {hostname}</p>
    <p>No database configured</p>
    <p>{reviews_text}</p>
    """
