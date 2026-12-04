"""Compatibility entry point for the modular voting system."""

from config import *
from database import get_connection, initialize_database
from election_service import add_election, close_election, show_elections
from candidate_service import add_candidate, delete_candidate, show_candidates, update_candidate
from voter_service import cast_vote, register_voter
from report_service import show_results, summarize_results
from utils import format_name, menu_notes, read_float, read_int
from main import main, print_menu


if __name__ == "__main__":
    main()
