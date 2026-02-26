import time
from typing import Optional

from ui.colours import col, LOG_COLOURS, COLOUR_MAP, GREY, CYAN, BOLD, GREEN, WHITE, RED, YELLOW, DIM
from core.strength import get_score_label, get_risk_level


# ── Log helper ────────────────────────────────────────────────────────────────

def log(message: str, level: str = "info", delay: float = 0.06):
    """
    Prints a single log line with an arrow prefix and colour based on level.

    Args:
        message: Text to display.
        level:   One of grey / info / warn / danger / good / system
        delay:   Seconds to pause after printing (creates a "live" feel).
    """
    colour = LOG_COLOURS.get(level, WHITE)
    print(col("  ▸ ", GREY) + col(message, colour))
    time.sleep(delay)


# ── Section headers ───────────────────────────────────────────────────────────

def section(title: str):
    """Prints a divider and section title."""
    print()
    print(col(f"  {'─' * 60}", GREY))
    print(col(f"  {title}", CYAN, BOLD))
    print(col(f"  {'─' * 60}", GREY))


# ── Banner ────────────────────────────────────────────────────────────────────

def print_banner():
    """Prints the startup banner."""
    print(col("""
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║        🔐  PASSWORD BREACH INTELLIGENCE SYSTEM                   ║
║                                                                  ║
║        K-Anonymity · SHA-1 · HaveIBeenPwned API                 ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝""", CYAN, BOLD))
    print()
    print(col("  ✦ Your password is ", GREY) +
          col("NEVER transmitted in full.", GREEN, BOLD))
    print(col("  ✦ Only the first 5 chars of its SHA-1 hash leave your machine.", GREY))
    print(col("  ✦ This is called k-anonymity — even HIBP can't see your password.\n", GREY))


def print_scan_section():
    """Prints the 'Running Breach Scan' section header."""
    section("🔍  RUNNING BREACH SCAN")
    print()


# ── Progress bar ──────────────────────────────────────────────────────────────

def progress_bar(score: int, width: int = 40) -> str:
    """
    Builds a coloured ASCII progress bar for the strength score.

    Args:
        score: 0-100 integer.
        width: Number of characters wide.

    Returns:
        String like "████████████░░░░░░░░░░  60/100"
    """
    filled = int(width * score / 100)
    _, colour_key = get_score_label(score)
    colour = COLOUR_MAP.get(colour_key, WHITE)

    bar = "█" * filled + "░" * (width - filled)
    return col(bar, colour) + col(f"  {score}/100", colour, BOLD)


# ── Results section ───────────────────────────────────────────────────────────

def print_results(breach_count: Optional[int], strength: dict):
    """Prints the main results: risk level, breach count, and strength score."""
    score = strength["score"]
    s_label, s_colour_key = get_score_label(score)
    s_colour = COLOUR_MAP.get(s_colour_key, WHITE)

    r_label, r_colour_key, r_desc = get_risk_level(breach_count, score)
    r_colour = COLOUR_MAP.get(r_colour_key, WHITE)

    section("📊  RESULTS")
    print()

    # Risk level row
    print(col(f"  {'RISK LEVEL':<14}", GREY) + col(f" {r_label}", r_colour, BOLD))
    print(col(f"  {'Detail':<14}", GREY)     + col(f" {r_desc}",  r_colour))

    # Breach count row (only if API responded)
    if breach_count is not None:
        if breach_count > 0:
            bc_str = col(f"{breach_count:,}", r_colour, BOLD)
        else:
            bc_str = col("0 — not found ✓", GREEN, BOLD)
        print(col(f"  {'Breach hits':<14}", GREY) + f" {bc_str}")

    # Strength row
    print()
    print(col(f"  {'STRENGTH':<14}", GREY) + col(f" {s_label}  ({score}/100)", s_colour, BOLD))
    print(f"  {progress_bar(score)}")


# ── Strength checklist ────────────────────────────────────────────────────────

def print_checklist(checks: dict):
    """Prints the 10-point strength checklist with ✓ / ✗ symbols."""
    section("✅  STRENGTH CHECKLIST")
    print()

    for key, (passed, label) in checks.items():
        icon  = col("  ✓", GREEN) if passed else col("  ✗", RED)
        text  = col(label, WHITE if passed else GREY)
        print(f"{icon}  {text}")


# ── Alternatives ──────────────────────────────────────────────────────────────

def print_alternatives(alternatives: dict):
    """Prints suggested secure passwords and passphrases."""
    section("🔑  SUGGESTED SECURE ALTERNATIVES")

    print()
    print(col("  Random passwords — maximum entropy, use a password manager:", GREY))
    print()
    for i, pwd in enumerate(alternatives["passwords"], start=1):
        print(f"    {col(str(i), CYAN, BOLD)}. {col(pwd, GREEN, BOLD)}")

    print()
    print(col("  Passphrases — easier to remember, still very strong:", GREY))
    print()
    for i, phrase in enumerate(alternatives["passphrases"], start=1):
        print(f"    {col(str(i), CYAN, BOLD)}. {col(phrase, GREEN, BOLD)}")

    print()
    print(col("  💡 Use Bitwarden or 1Password to store these securely.", GREY))
    print(col("     Never reuse the same password on multiple sites.", GREY))


# ── How it works ──────────────────────────────────────────────────────────────

def print_how_it_works():
    """Explains the k-anonymity model in simple steps."""
    section("⚙️   HOW K-ANONYMITY PROTECTS YOU")

    steps = [
        ("SHA-1",         "Your password is hashed locally using hashlib — never stored."),
        ("Prefix split",  "Only the FIRST 5 hex chars of the hash are sent to the API."),
        ("Range query",   "HIBP returns ~800 matching hash suffixes for that prefix."),
        ("Local match",   "We check YOUR suffix against the list — entirely offline."),
        ("Zero leak",     "Even HIBP's servers cannot determine what you checked."),
    ]

    print()
    for label, desc in steps:
        print(f"    {col(label.ljust(14), CYAN, BOLD)} {col(desc, GREY)}")


# ── Verdict ───────────────────────────────────────────────────────────────────

def print_verdict(breach_count: Optional[int], score: int):
    """Prints a final clear verdict."""
    section("🏁  VERDICT")
    print()

    if breach_count is not None and breach_count > 0:
        print(col("  ❌  This password has appeared in data breaches.", RED, BOLD))
        print(col("      Stop using it immediately on ALL accounts where it's used.", RED))

    elif breach_count == 0:
        print(col("  ✅  This password was NOT found in known breach databases.", GREEN, BOLD))
        if score < 70:
            print(col("      However, it is locally weak — consider strengthening it.", YELLOW))
        else:
            print(col("      It is also locally strong. Great choice!", GREEN))

    else:  # breach_count is None (API unavailable)
        print(col("  ⚠️   Breach database check unavailable — no internet connection.", YELLOW, BOLD))
        print(col("      Evaluate the strength score above to assess your password.", YELLOW))


# ── Footer ────────────────────────────────────────────────────────────────────

def print_footer():
    """Prints a closing tip."""
    print()
    print(col("  " + "─" * 60, GREY))
    print(col("  Stay safe. Use a password manager. Enable 2FA everywhere.", DIM))
    print(col("  " + "─" * 60, GREY))
    print()