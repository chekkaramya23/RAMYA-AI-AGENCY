import os
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "exam_seats.db"

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS seat_allocations (
                roll_number TEXT PRIMARY KEY,
                student_name TEXT,
                room_number TEXT,
                block_name TEXT,
                exam_date TEXT,
                exam_time TEXT,
                exam_name TEXT,
                center_name TEXT,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()

def upsert_allocations(records):
    with get_conn() as conn:
        conn.executemany("""
            INSERT INTO seat_allocations
            (roll_number, student_name, room_number, block_name,
             exam_date, exam_time, exam_name, center_name, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(roll_number) DO UPDATE SET
                student_name=excluded.student_name,
                room_number=excluded.room_number,
                block_name=excluded.block_name,
                exam_date=excluded.exam_date,
                exam_time=excluded.exam_time,
                exam_name=excluded.exam_name,
                center_name=excluded.center_name,
                updated_at=CURRENT_TIMESTAMP
        """, records)
        conn.commit()

def find_student(roll_number):
    with get_conn() as conn:
        return conn.execute(
            "SELECT * FROM seat_allocations WHERE LOWER(roll_number)=LOWER(?)",
            (roll_number.strip(),)
        ).fetchone()

def count_records():
    with get_conn() as conn:
        return conn.execute("SELECT COUNT(*) FROM seat_allocations").fetchone()[0]

def clear_records():
    with get_conn() as conn:
        conn.execute("DELETE FROM seat_allocations")
        conn.commit()

def get_admin_password():
    # Set ADMIN_PASSWORD as an environment variable for deployment.
    # Local demo default: change this before using real student data.
    try:
        import streamlit as st
        secret = st.secrets.get("ADMIN_PASSWORD", None)
    except Exception:
        secret = None
    return secret or os.environ.get("ADMIN_PASSWORD", "change-me-now")
