"""Console menu for the modular voting system."""

from config import APP_NAME, VALID_PARTIES
from database import initialize_database
from election_service import add_election, close_election, show_elections
from candidate_service import add_candidate, delete_candidate, show_candidates, update_candidate
from voter_service import cast_vote, register_voter
from report_service import show_results, summarize_results
from utils import menu_notes, read_int


def print_menu():
    """Print the main application menu."""
    print("\n" + "=" * 50)
    print(APP_NAME)
    print("=" * 50)
    menu_notes("Data is stored in voting.db", "Vote only once per election")
    print("1. Show elections")
    print("2. Create election")
    print("3. Show candidates")
    print("4. Add candidate")
    print("5. Update candidate")
    print("6. Delete candidate")
    print("7. Register voter")
    print("8. Cast vote")
    print("9. Show results")
    print("10. Show summarized results")
    print("11. Close election")
    print("0. Exit")


def main():
    """Run the voting-system menu loop."""
    initialize_database()
    running = True

    while running:
        print_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_elections()
        elif choice == "2":
            title = input("Election title: ").strip()
            if title:
                new_id = add_election(title)
                print("Created election ID:", new_id)
            else:
                print("Election title cannot be empty.")
        elif choice == "3":
            show_candidates(read_int("Election ID: "))
        elif choice == "4":
            election_id = read_int("Election ID: ")
            name = input("Candidate name: ")
            party_input = input("Party: ").strip().lower()
            party_options = {party: party for party in VALID_PARTIES}
            party = party_options.get(party_input, "independent")
            add_candidate(election_id, name, party)
        elif choice == "5":
            update_candidate(read_int("Candidate ID: "), input("New candidate name: "))
        elif choice == "6":
            delete_candidate(read_int("Candidate ID: "))
        elif choice == "7":
            register_voter(input("Voter number: "), input("Voter name: "))
        elif choice == "8":
            cast_vote(
                read_int("Election ID: "),
                input("Voter number: "),
                read_int("Candidate ID: "),
            )
        elif choice == "9":
            show_results(read_int("Election ID: "))
        elif choice == "10":
            summarize_results(read_int("Election ID: "))
        elif choice == "11":
            close_election(read_int("Election ID: "))
        elif choice == "0":
            print("Goodbye!")
            running = False
        else:
            print("Unknown option.")


if __name__ == "__main__":
    main()
