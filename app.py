from flask import Flask, render_template, jsonify
import sqlite3
import requests
from datetime import datetime

app = Flask(__name__)
DATABASE = "quotes.db"
QUOTE_API_URL = "https://dummyjson.com/quotes/random"


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_db_connection()
    connection.execute("""
        CREATE TABLE IF NOT EXISTS quote_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            api_quote_id INTEGER,
            quote TEXT NOT NULL,
            author TEXT NOT NULL,
            saved_at TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/quote", methods=["GET"])
def get_random_quote():
    try:
        response = requests.get(QUOTE_API_URL, timeout=10)
        response.raise_for_status()
        data = response.json()

        quote = data.get("quote")
        author = data.get("author")
        api_quote_id = data.get("id")

        if not quote or not author:
            return jsonify({"error": "The quote service returned incomplete data."}), 502

        connection = get_db_connection()
        connection.execute(
            """
            INSERT INTO quote_history (api_quote_id, quote, author, saved_at)
            VALUES (?, ?, ?, ?)
            """,
            (api_quote_id, quote, author, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        )
        connection.commit()
        connection.close()

        return jsonify({"quote": quote, "author": author})

    except requests.RequestException:
        return jsonify({
            "error": "Could not connect to the quote API. Please check your internet connection and try again."
        }), 502
    except (ValueError, KeyError):
        return jsonify({"error": "Could not read the quote from the API."}), 502


@app.route("/api/history", methods=["GET"])
def get_quote_history():
    connection = get_db_connection()
    rows = connection.execute(
        """
        SELECT id, quote, author, saved_at
        FROM quote_history
        ORDER BY id DESC
        LIMIT 50
        """
    ).fetchall()
    connection.close()

    history = [dict(row) for row in rows]
    return jsonify(history)


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
