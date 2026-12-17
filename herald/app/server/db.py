"""Работа с SQLite (схема раздела 6.5 ТЗ)."""

from __future__ import annotations

import sqlite3
from pathlib import Path

APPDATA_DIR = Path.home() / "AppData" / "Roaming" / "Gerald"
DB_PATH = APPDATA_DIR / "herald.db"


def get_connection() -> sqlite3.Connection:
    APPDATA_DIR.mkdir(parents=True, exist_ok=True)
    (APPDATA_DIR / "projects").mkdir(parents=True, exist_ok=True)
    (APPDATA_DIR / "projects" / "backup").mkdir(parents=True, exist_ok=True)
    (APPDATA_DIR / "library").mkdir(parents=True, exist_ok=True)
    (APPDATA_DIR / "logs").mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_connection()
    try:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS projects (
                id          TEXT PRIMARY KEY,
                name        TEXT NOT NULL,
                created     TEXT NOT NULL,
                modified    TEXT NOT NULL,
                thumb       BLOB,
                file_path   TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS user_elements (
                id          TEXT PRIMARY KEY,
                name        TEXT NOT NULL,
                category    TEXT NOT NULL,
                file_path   TEXT NOT NULL,
                anchor_x    REAL NOT NULL,
                anchor_y    REAL NOT NULL,
                imported    TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS settings (
                key         TEXT PRIMARY KEY,
                value       TEXT NOT NULL
            );
            """
        )
        conn.commit()
    finally:
        conn.close()
