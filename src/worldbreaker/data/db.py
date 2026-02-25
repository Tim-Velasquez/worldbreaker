from __future__ import annotations

import sqlite3
from pathlib import Path

from worldbreaker.config import config

_DB_PATH = Path(config["garmin"]["db_path"])


def _connection() -> sqlite3.Connection:
    _DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(_DB_PATH)


def init_db() -> None:
    """Create tables if they don't already exist."""
    with _connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS activities (
                activity_id   INTEGER PRIMARY KEY,
                activity_type TEXT,
                start_time    TEXT,
                duration_s    INTEGER,
                distance_m    REAL,
                calories      INTEGER,
                avg_hr        INTEGER,
                fetched_at    TEXT DEFAULT (datetime('now'))
            )
        """)


def upsert_activities(activities: list[dict]) -> None:
    """Insert or replace activity dicts from the Garmin API."""
    rows = [
        (
            a.get("activityId"),
            a.get("activityType", {}).get("typeKey"),
            a.get("startTimeLocal"),
            a.get("duration"),
            a.get("distance"),
            a.get("calories"),
            a.get("averageHR"),
        )
        for a in activities
    ]
    with _connection() as conn:
        conn.executemany(
            """
            INSERT OR REPLACE INTO activities
                (activity_id, activity_type, start_time, duration_s, distance_m, calories, avg_hr)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            rows,
        )


def get_recent_activities(days: int = 7) -> list[dict]:
    """Return activities from the last N days as a list of dicts."""
    with _connection() as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.execute(
            """
            SELECT * FROM activities
            WHERE start_time >= datetime('now', ?)
            ORDER BY start_time DESC
            """,
            (f"-{days} days",),
        )
        return [dict(row) for row in cur.fetchall()]
