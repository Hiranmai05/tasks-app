"""
database.py
Handles all SQLite persistence for the task manager.
"""

import sqlite3
import os
from datetime import datetime
from pathlib import Path


def get_db_path() -> str:
    """Store the database in the user's home directory under .taskmanager/"""
    app_dir = Path.home() / ".taskmanager"
    app_dir.mkdir(exist_ok=True)
    return str(app_dir / "tasks.db")


class Database:
    def __init__(self, db_path: str = None):
        self.db_path = db_path or get_db_path()
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        self._create_tables()

    def _create_tables(self):
        cur = self.conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                color TEXT DEFAULT '#3b82f6'
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                notes TEXT DEFAULT '',
                category_id INTEGER,
                due_date TEXT,
                completed INTEGER DEFAULT 0,
                created_at TEXT NOT NULL,
                FOREIGN KEY (category_id) REFERENCES categories (id) ON DELETE SET NULL
            )
        """)
        self.conn.commit()

        # Seed a default category if none exist
        cur.execute("SELECT COUNT(*) FROM categories")
        if cur.fetchone()[0] == 0:
            self.add_category("General", "#3b82f6")

    # ---------------- Categories ----------------

    def add_category(self, name: str, color: str = "#3b82f6") -> int:
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO categories (name, color) VALUES (?, ?)", (name, color)
        )
        self.conn.commit()
        return cur.lastrowid

    def get_categories(self):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM categories ORDER BY name")
        return cur.fetchall()

    def delete_category(self, category_id: int):
        cur = self.conn.cursor()
        cur.execute("DELETE FROM categories WHERE id = ?", (category_id,))
        self.conn.commit()

    # ---------------- Tasks ----------------

    def add_task(self, title: str, notes: str = "", category_id: int = None,
                 due_date: str = None) -> int:
        cur = self.conn.cursor()
        cur.execute(
            """INSERT INTO tasks (title, notes, category_id, due_date, completed, created_at)
               VALUES (?, ?, ?, ?, 0, ?)""",
            (title, notes, category_id, due_date, datetime.now().isoformat())
        )
        self.conn.commit()
        return cur.lastrowid

    def update_task(self, task_id: int, **fields):
        if not fields:
            return
        allowed = {"title", "notes", "category_id", "due_date", "completed"}
        sets = []
        values = []
        for k, v in fields.items():
            if k in allowed:
                sets.append(f"{k} = ?")
                values.append(v)
        if not sets:
            return
        values.append(task_id)
        cur = self.conn.cursor()
        cur.execute(f"UPDATE tasks SET {', '.join(sets)} WHERE id = ?", values)
        self.conn.commit()

    def delete_task(self, task_id: int):
        cur = self.conn.cursor()
        cur.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        self.conn.commit()

    def get_tasks(self, category_id: int = None, search: str = None,
                  include_completed: bool = True):
        cur = self.conn.cursor()
        query = """
            SELECT tasks.*, categories.name as category_name, categories.color as category_color
            FROM tasks
            LEFT JOIN categories ON tasks.category_id = categories.id
            WHERE 1=1
        """
        params = []
        if category_id is not None:
            query += " AND tasks.category_id = ?"
            params.append(category_id)
        if search:
            query += " AND (tasks.title LIKE ? OR tasks.notes LIKE ?)"
            params.append(f"%{search}%")
            params.append(f"%{search}%")
        if not include_completed:
            query += " AND tasks.completed = 0"
        query += " ORDER BY tasks.completed ASC, tasks.due_date IS NULL, tasks.due_date ASC, tasks.created_at DESC"
        cur.execute(query, params)
        return cur.fetchall()

    def close(self):
        self.conn.close()
