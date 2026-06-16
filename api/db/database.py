# api/db/database.py

import sqlite3
import os
from pathlib import Path

DB_PATH = os.environ.get("DB_PATH", str(Path(__file__).parent / "tcg.db"))


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    schema_path = Path(__file__).parent / "schema.sql"
    with get_connection() as conn:
        conn.executescript(schema_path.read_text())
        conn.commit()


def log_pipeline_run(cards_processed, errors, duration, status, notes=None):
    from datetime import date
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO pipeline_log (run_date, cards_processed, errors, duration_secs, status, notes)
            VALUES (?, ?, ?, ?, ?, ?)
        """, [date.today().isoformat(), cards_processed, errors, duration, status, notes])
        conn.commit()
