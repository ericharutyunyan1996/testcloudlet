"""Notes: a small web application with a page, a REST API, and a PostgreSQL database.

TestCloudlet connects it to its database with the DATABASE_URL variable (the PostgreSQL template's generic preset).
"""

from __future__ import annotations

import os
import time

import psycopg
from flask import Flask, jsonify, request, send_from_directory
from psycopg.rows import dict_row

DATABASE_URL = os.environ["DATABASE_URL"]
app = Flask(__name__, static_folder="static")


def connect() -> psycopg.Connection:
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)


def prepare_database() -> None:
    for attempt in range(30):  # the database may still be starting
        try:
            with connect() as db:
                db.execute(
                    "CREATE TABLE IF NOT EXISTS notes ("
                    " id SERIAL PRIMARY KEY,"
                    " title TEXT NOT NULL,"
                    " body TEXT NOT NULL DEFAULT '',"
                    " done BOOLEAN NOT NULL DEFAULT FALSE,"
                    " created_at TIMESTAMPTZ NOT NULL DEFAULT now())"
                )
            return
        except psycopg.OperationalError:
            if attempt == 29:
                raise
            time.sleep(2)


def as_json(row: dict) -> dict:
    return {**row, "created_at": row["created_at"].isoformat()}


@app.get("/")
def page():
    return send_from_directory(app.static_folder, "index.html")


@app.get("/health")
def health():
    with connect() as db:
        db.execute("SELECT 1")
    return {"status": "ok"}


@app.get("/api/notes")
def list_notes():
    with connect() as db:
        rows = db.execute("SELECT * FROM notes ORDER BY id DESC").fetchall()
    return jsonify([as_json(r) for r in rows])


@app.post("/api/notes")
def create_note():
    data = request.get_json(silent=True) or {}
    title = str(data.get("title", "")).strip()
    if not title:
        return {"error": "title is required"}, 400
    with connect() as db:
        row = db.execute(
            "INSERT INTO notes (title, body) VALUES (%s, %s) RETURNING *", (title, str(data.get("body", "")))
        ).fetchone()
    return as_json(row), 201


@app.patch("/api/notes/<int:note_id>")
def update_note(note_id: int):
    data = request.get_json(silent=True) or {}
    with connect() as db:
        row = db.execute(
            "UPDATE notes SET done = COALESCE(%s, done), title = COALESCE(%s, title) WHERE id = %s RETURNING *",
            (data.get("done"), data.get("title"), note_id),
        ).fetchone()
    return (as_json(row), 200) if row else ({"error": "not found"}, 404)


@app.delete("/api/notes/<int:note_id>")
def delete_note(note_id: int):
    with connect() as db:
        deleted = db.execute("DELETE FROM notes WHERE id = %s", (note_id,)).rowcount
    return ("", 204) if deleted else ({"error": "not found"}, 404)


prepare_database()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
