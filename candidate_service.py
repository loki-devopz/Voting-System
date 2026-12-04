"""Candidate CRUD and candidate listing operations."""

from database import get_connection
from utils import format_name


def add_candidate(election_id, name, party):
    """Insert a candidate linked to an election."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO candidates (election_id, name, party) VALUES (?, ?, ?)",
        (election_id, format_name(name), party.strip().lower()),
    )
    connection.commit()
    connection.close()
    print("Candidate added.")


def update_candidate(candidate_id, new_name):
    """Update a candidate name."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("UPDATE candidates SET name = ? WHERE id = ?", (format_name(new_name), candidate_id))
    connection.commit()
    changed = cursor.rowcount
    connection.close()
    print("Candidate updated." if changed else "Candidate not found.")
    return changed > 0


def delete_candidate(candidate_id):
    """Delete a candidate and report affected rows."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM candidates WHERE id = ?", (candidate_id,))
    connection.commit()
    deleted = cursor.rowcount
    connection.close()
    print("Candidate deleted." if deleted else "Candidate not found.")


def show_candidates(election_id):
    """Show candidates using a JOIN relationship."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """
        SELECT c.id, c.name, c.party, e.title
        FROM candidates AS c
        JOIN elections AS e ON c.election_id = e.id
        WHERE c.election_id = ?
        ORDER BY c.name
        """,
        (election_id,),
    )
    candidates = cursor.fetchall()
    connection.close()

    print("\nCandidates")
    if not candidates:
        print("No candidates found.")
    for candidate_id, name, party, election_title in candidates:
        print("{} | {} | {} | {}".format(candidate_id, name, party, election_title))
    return candidates
