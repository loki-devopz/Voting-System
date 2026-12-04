"""SQLite connection and schema management."""

import sqlite3
from datetime import datetime

from config import DATABASE


def get_connection():
    """Open a SQLite connection and enable foreign-key enforcement."""
    connection = sqlite3.connect(DATABASE)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database():
    """Create tables and insert sample data for a first run."""
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS elections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            status TEXT NOT NULL,
            created_on TEXT NOT NULL
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS candidates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            election_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            party TEXT NOT NULL,
            percentage REAL NOT NULL DEFAULT 0.0,
            FOREIGN KEY (election_id) REFERENCES elections(id)
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS voters (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            voter_number TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS votes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            election_id INTEGER NOT NULL,
            candidate_id INTEGER NOT NULL,
            voter_id INTEGER NOT NULL,
            voted_on TEXT NOT NULL,
            FOREIGN KEY (election_id) REFERENCES elections(id),
            FOREIGN KEY (candidate_id) REFERENCES candidates(id),
            FOREIGN KEY (voter_id) REFERENCES voters(id),
            UNIQUE (election_id, voter_id)
        )
        """
    )

    cursor.execute("SELECT COUNT(*) FROM elections")
    election_count = cursor.fetchone()[0]
    if election_count == 0:
        cursor.execute(
            "INSERT INTO elections (title, status, created_on) VALUES (?, ?, ?)",
            ("Student Council Election", "open", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
        )
        election_id = cursor.lastrowid
        sample_candidates = [
            ("Asha Patel", "student party"),
            ("Rahul Verma", "progressive"),
            ("Maya Singh", "independent"),
        ]
        cursor.executemany(
            "INSERT INTO candidates (election_id, name, party) VALUES (?, ?, ?)",
            [(election_id, name, party) for name, party in sample_candidates],
        )

    connection.commit()
    connection.close()
