import sqlite3
import time
from typing import List, Tuple, Optional
from config import DB_PATH

_conn = None

def _get_conn():
    global _conn
    if _conn is None:
        _conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    return _conn

def init_db():
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS cache (
        id INTEGER PRIMARY KEY,
        query TEXT UNIQUE,
        normalized TEXT,
        answer TEXT,
        model TEXT,
        created_at INTEGER
    )
    """)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS usage (
        day TEXT PRIMARY KEY,
        calls INTEGER
    )
    """)
    conn.commit()

def get_all_cached_querys() -> List[Tuple[int, str, str, str]]:
    # Return list of tuples (id, query, normalized, answer).
    conn = _get_conn()
    cur = conn.cursor()
    rows = cur.execute("SELECT id, query, normalized, answer FROM cache").fetchall()
    return rows

def getexactquery(query: str) -> Optional[Tuple[int, str, str, str]]:
    conn = _get_conn()
    cur = conn.cursor()
    row = cur.execute("SELECT id, query, normalized, answer FROM cache WHERE query = ?", (query,)).fetchone()
    return row

# ---------------------------------------------------------------------
# NOTE: The function below is currently not used anywhere.
# It was originally designed to retrieve cached answers by the
# *normalized* version of a question (e.g., "what is genai" instead of
# "What is GenAI?"), to catch exact normalized matches before doing
# fuzzy comparisons.
#
# Keep it commented for now — it can be re-enabled later if you:
#   1. Move normalization logic entirely into cache.py, or
#   2. Want to handle normalized lookups before calling fuzzy search.
#
# To use it again, simply uncomment and call it inside get_cached_answer().
# ---------------------------------------------------------------------
# def get_by_normalized(norm: str) -> Optional[Tuple[int, str, str, str]]:
#     conn = _get_conn()
#     cur = conn.cursor()
#     row = cur.execute("SELECT id, query, normalized, answer FROM cache WHERE normalized = ?", (norm,)).fetchone()
#     return row

def store_cached_answer(query: str, answer: str, model: str = "gemini-2.5-flash-lite"):
    import re
    norm = (query or "").lower().strip()
    norm = re.sub(r"[^\w\s]", "", norm)
    norm = re.sub(r"\s+", " ", norm)
    now = int(time.time())
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT OR REPLACE INTO cache (query, normalized, answer, model, created_at) VALUES (?, ?, ?, ?, ?)",
        (query, norm, answer, model, now)
    )
    conn.commit()

# Usage tracking
def increment_usage():
    day = time.strftime("%Y-%m-%d")
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO usage (day, calls) VALUES (?, 1) ON CONFLICT(day) DO UPDATE SET calls = calls + 1", (day,))
    conn.commit()
    calls = cur.execute("SELECT calls FROM usage WHERE day = ?", (day,)).fetchone()[0]
    return calls

def check_quota() -> int:
    day = time.strftime("%Y-%m-%d")
    conn = _get_conn()
    cur = conn.cursor()
    row = cur.execute("SELECT calls FROM usage WHERE day = ?", (day,)).fetchone()
    return row[0] if row else 0