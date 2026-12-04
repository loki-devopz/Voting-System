"""Election creation, listing, and status operations."""

from datetime import datetime

from database import get_connection


def show_elections():
    """Display all elections."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT id, title, status, created_on FROM elections ORDER BY id")
    rows = cursor.fetchall()
    connection.close()

    print("\nElections")
    print("-" * 60)
    if not rows:
        print("No elections found.")
        return []

    for election in rows:
        election_id, title, status, created_on = election
        print("{} | {} | {} | {}".format(election_id, title, status, created_on))
    return rows


def add_election(title, status="open"):
    """Insert a new election and return its generated ID."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO elections (title, status, created_on) VALUES (?, ?, ?)",
        (title.strip(), status.strip().lower(), datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
    )
    new_id = cursor.lastrowid
    connection.commit()
    connection.close()
    return new_id


def close_election(election_id):
    """Close an election."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("UPDATE elections SET status = ? WHERE id = ?", ("closed", election_id))
    connection.commit()
    changed = cursor.rowcount
    connection.close()
    print("Election closed." if changed else "Election not found.")
