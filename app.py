from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("notes.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_db()
    notes = conn.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()
    conn.close()

    return jsonify([dict(note) for note in notes])

@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json()
    content = data.get("content", "").strip()

    if not content:
        return jsonify({"error": "Note cannot be empty"}), 400

    conn = get_db()
    cursor = conn.execute(
        "INSERT INTO notes (content) VALUES (?)",
        (content,)
    )
    conn.commit()
    note_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "id": note_id,
        "content": content
    }), 201

if __name__ == "__main__":
    create_table()
    app.run(debug=True)