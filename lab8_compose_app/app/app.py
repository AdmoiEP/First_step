import os
import time

import mysql.connector
from flask import Flask, redirect, render_template, request, url_for
from mysql.connector import Error

app = Flask(__name__)

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "db"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "database": os.getenv("DB_NAME", "lab8db"),
    "user": os.getenv("DB_USER", "labuser"),
    "password": os.getenv("DB_PASSWORD", "labpass"),
}

SORT_OPTIONS = {
    "newest": ("created_at DESC", "Newest first"),
    "oldest": ("created_at ASC", "Oldest first"),
    "title_asc": ("title ASC", "Title A-Z"),
    "title_desc": ("title DESC", "Title Z-A"),
}


def get_connection(retries=20, delay=2):
    """Create a MySQL connection with startup retries."""
    last_error = None
    for _ in range(retries):
        try:
            return mysql.connector.connect(**DB_CONFIG)
        except Error as err:
            last_error = err
            time.sleep(delay)
    raise RuntimeError(f"Could not connect to database: {last_error}")


def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(150) NOT NULL,
            details VARCHAR(255) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    connection.commit()
    cursor.close()
    connection.close()


@app.get("/")
def index():
    sort_key = request.args.get("sort", "newest")
    order_by = SORT_OPTIONS.get(sort_key, SORT_OPTIONS["newest"])[0]

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(f"SELECT id, title, details, created_at FROM tasks ORDER BY {order_by}")
    tasks = cursor.fetchall()
    cursor.close()
    connection.close()

    return render_template(
        "index.html",
        tasks=tasks,
        selected_sort=sort_key,
        sort_options={key: value[1] for key, value in SORT_OPTIONS.items()},
    )


@app.post("/add")
def add_task():
    title = request.form.get("title", "").strip()
    details = request.form.get("details", "").strip()
    if not title or not details:
        return redirect(url_for("index"))

    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO tasks (title, details) VALUES (%s, %s)",
        (title, details),
    )
    connection.commit()
    cursor.close()
    connection.close()
    return redirect(url_for("index"))


@app.post("/delete/<int:task_id>")
def delete_task(task_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
    connection.commit()
    cursor.close()
    connection.close()
    return redirect(url_for("index"))


if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=int(os.getenv("APP_PORT", "5000")))
