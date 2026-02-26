from ui.prompts import get_password, ask_again
from ui.display import (
    print_banner,
    print_scan_section,
    print_results,
    print_checklist,
    print_alternatives,
    print_how_it_works,
    print_verdict,
    print_footer,
)

from core.hibp import check_hibp
from core.strength import analyse_strength
from core.generator import generate_password, generate_passphrase


def run():
    """Main loop — runs the full breach check for one password."""
    print_banner()

    while True:
        password = get_password()

        print_scan_section()

        breach_count = check_hibp(password)
        strength     = analyse_strength(password)

        alternatives = {
            "passwords":   [generate_password(20)  for _ in range(3)],
            "passphrases": [generate_passphrase(4) for _ in range(2)],
        }

        print_results(breach_count, strength)
        print_checklist(strength["checks"])
        print_alternatives(alternatives)
        print_how_it_works()
        print_verdict(breach_count, strength["score"])
        print_footer()

        if not ask_again():
            break


if __name__ == "__main__":
    run()