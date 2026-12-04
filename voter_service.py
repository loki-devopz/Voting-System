"""Voter registration and vote casting operations."""

import sqlite3
from datetime import datetime

from database import get_connection
from utils import format_name


def register_voter(voter_number, name):
    """Register a voter using a parameterized query."""
    connection = get_connection()
    cursor = connection.cursor()
    normalized_number = voter_number.strip().upper()
    try:
        cursor.execute(
            "INSERT INTO voters (voter_number, name) VALUES (?, ?)",
            (normalized_number, format_name(name)),
        )
        connection.commit()
        print("Voter registered.")
        return cursor.lastrowid
    except sqlite3.IntegrityError:
        print("That voter number is already registered.")
        cursor.execute("SELECT id FROM voters WHERE voter_number = ?", (normalized_number,))
        voter = cursor.fetchone()
        return voter[0] if voter else None
    finally:
        connection.close()


def cast_vote(election_id, voter_number, candidate_id):
    """Cast one vote per voter for a selected election."""
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT id, status FROM elections WHERE id = ?", (election_id,))
    election = cursor.fetchone()
    if election is None:
        print("Election not found.")
        connection.close()
        return False
    if election[1].lower() != "open":
        print("This election is closed.")
        connection.close()
        return False

    cursor.execute(
        "SELECT id FROM voters WHERE voter_number = ?",
        (voter_number.strip().upper(),),
    )
    voter = cursor.fetchone()
    if voter is None:
        print("Voter is not registered.")
        connection.close()
        return False

    cursor.execute(
        "SELECT id FROM candidates WHERE id = ? AND election_id = ?",
        (candidate_id, election_id),
    )
    if cursor.fetchone() is None:
        print("Candidate does not belong to this election.")
        connection.close()
        return False

    try:
        cursor.execute(
            "INSERT INTO votes (election_id, candidate_id, voter_id, voted_on) VALUES (?, ?, ?, ?)",
            (
                election_id,
                candidate_id,
                voter[0],
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ),
        )
        connection.commit()
        print("Vote cast successfully.")
        return True
    except sqlite3.IntegrityError:
        print("This voter has already voted in the election.")
        return False
    finally:
        connection.close()
