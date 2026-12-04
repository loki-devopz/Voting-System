"""Input, formatting, and string helper functions."""


def read_int(prompt):
    """Read and validate an integer using exception handling."""
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Invalid number. Please enter a whole number.")


def read_float(prompt):
    """Read and validate a floating-point number."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Invalid number. Please enter a decimal number.")


def format_name(name):
    """Normalize a name for consistent storage."""
    return " ".join(name.strip().lower().title().split())


def menu_notes(*notes):
    """Accept variable-length arguments and display optional menu notes."""
    for note in notes:
        print("- " + str(note))
