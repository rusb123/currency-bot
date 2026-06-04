import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "rates.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS rates (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                base      TEXT NOT NULL,
                currency  TEXT NOT NULL,
                rate      REAL NOT NULL,
                fetched_at DATETIME DEFAULT (datetime('now'))
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS subscriptions (
                user_id   INTEGER NOT NULL,
                currency  TEXT NOT NULL,
                PRIMARY KEY (user_id, currency)
            )
        """)
        conn.commit()


def save_rates(base: str, rates: dict):
    with get_connection() as conn:
        conn.executemany(
            "INSERT INTO rates (base, currency, rate) VALUES (?, ?, ?)",
            [(base, currency, rate) for currency, rate in rates.items()],
        )
        conn.commit()


def get_latest_rates(base: str) -> dict:
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT currency, rate FROM rates
            WHERE base = ? AND fetched_at = (
                SELECT MAX(fetched_at) FROM rates WHERE base = ?
            )
        """, (base, base)).fetchall()
    return {row[0]: row[1] for row in rows}


def get_history(base: str, currency: str, days: int = 7) -> list:
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT DATE(fetched_at) as day, AVG(rate) as avg_rate
            FROM rates
            WHERE base = ? AND currency = ?
              AND fetched_at >= datetime('now', ? || ' days')
            GROUP BY day
            ORDER BY day
        """, (base, currency, f"-{days}")).fetchall()
    return [{"date": row[0], "rate": row[1]} for row in rows]


def add_subscription(user_id: int, currency: str):
    with get_connection() as conn:
        conn.execute(
            "INSERT OR IGNORE INTO subscriptions (user_id, currency) VALUES (?, ?)",
            (user_id, currency),
        )
        conn.commit()


def remove_subscription(user_id: int, currency: str):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM subscriptions WHERE user_id = ? AND currency = ?",
            (user_id, currency),
        )
        conn.commit()


def get_subscriptions(user_id: int) -> list:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT currency FROM subscriptions WHERE user_id = ?", (user_id,)
        ).fetchall()
    return [row[0] for row in rows]


def get_all_subscribers() -> dict:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT user_id, currency FROM subscriptions"
        ).fetchall()
    result = {}
    for user_id, currency in rows:
        result.setdefault(user_id, []).append(currency)
    return result
