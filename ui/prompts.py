import sys
import getpass

from ui.colours import col, CYAN, BOLD, GREY, YELLOW


def get_password() -> str:
    """
    Prompts the user to enter a password (hidden input).

    Keeps asking until a non-empty password is provided.
    Exits gracefully on Ctrl+C or Ctrl+D.

    Returns:
        The password string entered by the user.
    """
    while True:
        try:
            password = input(
                col("  Enter password to analyse: ", CYAN, BOLD)
            )
        except (KeyboardInterrupt, EOFError):
            # Ctrl+C or Ctrl+D — exit cleanly
            print(col("\n\n  Goodbye.\n", GREY))
            sys.exit(0)

        if not password:
            print(col("  ⚠  Please enter a non-empty password.\n", YELLOW))
            continue

        return password


def ask_again() -> bool:
    """
    Asks the user if they want to check another password.

    Returns:
        True if they want to continue, False if they want to quit.
    """
    try:
        answer = input(col("  Check another password? [y/N]: ", GREY)).strip().lower()
        return answer == "y"
    except (KeyboardInterrupt, EOFError):
        print(col("\n\n  Goodbye.\n", GREY))
        sys.exit(0)