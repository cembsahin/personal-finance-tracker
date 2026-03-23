"""
Initialize the SQLite database.

Run this once to create the database and tables:
    python init_db.py
"""

import sqlite3
import os


DB_PATH = os.path.join(os.path.dirname(__file__), "database", "finance.db")
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), "database", "schema.sql")


def init_db():
    """Create the database and tables from schema.sql."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    with open(SCHEMA_PATH, "r") as f:
        conn.executescript(f.read())

    conn.commit()
    conn.close()

    print(f"Database created at {DB_PATH}")


if __name__ == "__main__":
    init_db()
