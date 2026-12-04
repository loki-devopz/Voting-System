"""Voting results and statistical summaries."""

import statistics

from database import get_connection


def show_results(election_id):
    """Calculate candidate percentages and aggregate totals."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """
        SELECT c.id, c.name, COUNT(v.id) AS vote_count
        FROM candidates AS c
        LEFT JOIN votes AS v ON v.candidate_id = c.id
        WHERE c.election_id = ?
        GROUP BY c.id, c.name
        ORDER BY vote_count DESC, c.name ASC
        """,
        (election_id,),
    )
    results = cursor.fetchall()
    cursor.execute("SELECT COUNT(*) FROM votes WHERE election_id = ?", (election_id,))
    total_votes = cursor.fetchone()[0]

    print("\nElection Results")
    print("-" * 60)
    vote_counts = [result[2] for result in results]
    average = statistics.mean(vote_counts) if vote_counts else 0
    median = statistics.median(vote_counts) if vote_counts else 0

    for candidate_id, name, vote_count in results:
        percentage = round((vote_count / total_votes * 100), 2) if total_votes else 0.0
        print("{} | {} | {} votes | {}%".format(candidate_id, name, vote_count, percentage))
        cursor.execute("UPDATE candidates SET percentage = ? WHERE id = ?", (percentage, candidate_id))

    connection.commit()
    connection.close()
    print("Total votes: " + str(total_votes))
    print(f"Average votes: {average:.2f}")
    print(f"Median votes: {median:.2f}")
    return results


def summarize_results(election_id):
    """Demonstrate built-in functions, map, lambda, and comprehensions."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "SELECT name, COUNT(v.id) FROM candidates AS c "
        "LEFT JOIN votes AS v ON v.candidate_id = c.id "
        "WHERE c.election_id = ? GROUP BY c.id",
        (election_id,),
    )
    rows = cursor.fetchall()
    connection.close()

    names = [name for name, count in rows]
    counts = list(map(lambda pair: pair[1], rows))
    count_lookup = {name: count for name, count in rows}
    total = sum(counts)
    winner = max(rows, key=lambda row: row[1]) if rows else None

    print("Candidates:", names)
    print("Vote lookup:", count_lookup)
    print("Candidate count:", len(rows))
    print("Total votes:", total)
    print("Winning result:", winner if winner is not None else ("None", 0))
