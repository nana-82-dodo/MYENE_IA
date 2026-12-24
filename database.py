import os
import sqlite3
from pathlib import Path

def get_db(database_path):
    Path(database_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(database_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db(database_path):
    conn = get_db(database_path)
    conn.executescript("""
    CREATE TABLE IF NOT EXISTS sources (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        source_type TEXT NOT NULL CHECK(source_type IN ('written','oral','audio','archive','other')),
        reference TEXT DEFAULT '',
        consent TEXT NOT NULL DEFAULT 'pending' CHECK(consent IN ('pending','granted','refused')),
        notes TEXT DEFAULT '',
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
    );
    CREATE TABLE IF NOT EXISTS dictionary_entries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        french TEXT NOT NULL,
        galwa TEXT NOT NULL,
        explanation TEXT DEFAULT '',
        source_id INTEGER NOT NULL,
        status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','published','rejected')),
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(source_id) REFERENCES sources(id)
    );
    CREATE TABLE IF NOT EXISTS expressions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        french TEXT NOT NULL,
        galwa TEXT NOT NULL,
        explanation TEXT DEFAULT '',
        source_id INTEGER NOT NULL,
        status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','published','rejected')),
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(source_id) REFERENCES sources(id)
    );
    CREATE TABLE IF NOT EXISTS expression_reviews (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        expression_id INTEGER NOT NULL,
        decision TEXT NOT NULL CHECK(decision IN ('published','rejected')),
        comment TEXT DEFAULT '',
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(expression_id) REFERENCES expressions(id) ON DELETE CASCADE
    );
    """)
    conn.commit()
    conn.close()
