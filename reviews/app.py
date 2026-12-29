import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)
DB_PATH = "/tmp/reviews.db"

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS reviews (id INTEGER PRIMARY KEY AUTOINCREMENT, product TEXT, stars INTEGER, text TEXT)"
        )

init_db()

@app.route("/health")
def health():
    return jsonify({"service": "reviews", "status": "ok"})

@app.route("/api/reviews", methods=["GET"])
def get_reviews():
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute("SELECT id, product, stars, text FROM reviews").fetchall()
    return jsonify([{"id": r[0], "product": r[1], "stars": r[2], "text": r[3]} for r in rows])

@app.route("/api/reviews", methods=["POST"])
def add_review():
    data = request.get_json(force=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO reviews (product, stars, text) VALUES (?, ?, ?)",
            (data.get("product", ""), data.get("stars", 5), data.get("text", "")),
        )
    return jsonify({"status": "created"}), 201
