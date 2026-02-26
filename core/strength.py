"""
strength.py
───────────
Analyses the strength of a password using multiple criteria.

WHY LOCAL ANALYSIS?
  Even if a password isn't in a breach database, it might still be weak.
  A password like "Zxcvbn!1" has never been breached but is terrible.
  We score it locally across 10 criteria to give a full picture.

SCORING:
  Each check has a weight (how many points it contributes).
  Total possible = 100 points.
  Score ranges:
    80–100 → STRONG
    60–79  → MODERATE
    40–59  → WEAK
     0–39  → VERY WEAK
"""

import re

from config.settings import COMMON_PASSWORDS, SCORE_WEIGHTS


def analyse_strength(password: str) -> dict:
    """
    Runs 10 checks on the password and returns a score + detailed results.

    Args:
        password: The plain-text password to analyse.

    Returns:
        dict with keys:
            - "score": int 0-100
            - "checks": dict of {check_key: (passed: bool, label: str)}
    """
    checks = {
        # --- Length checks (longer = stronger) ---
        "length_8": (
            len(password) >= 8,
            "At least 8 characters",
        ),
        "length_12": (
            len(password) >= 12,
            "At least 12 characters",
        ),
        "length_16": (
            len(password) >= 16,
            "At least 16 characters (recommended)",
        ),

        # --- Character variety ---
        "uppercase": (
            bool(re.search(r"[A-Z]", password)),
            "Contains uppercase letter (A-Z)",
        ),
        "lowercase": (
            bool(re.search(r"[a-z]", password)),
            "Contains lowercase letter (a-z)",
        ),
        "digit": (
            bool(re.search(r"\d", password)),
            "Contains a digit (0-9)",
        ),
        "special": (
            bool(re.search(r"[^A-Za-z0-9]", password)),
            "Contains special character (!@#$...)",
        ),

        # --- Pattern avoidance ---
        "no_common": (
            password.lower() not in COMMON_PASSWORDS,
            "Not a known common password",
        ),
        "no_repeat": (
            not bool(re.search(r"(.)\1{2,}", password)),
            "No repeated characters (aaa, 111...)",
        ),
        "no_sequence": (
            not bool(re.search(
                r"(abc|bcd|cde|def|efg|fgh|ghi|hij|ijk|jkl|klm|lmn|mno|nop|"
                r"opq|pqr|qrs|rst|stu|tuv|uvw|vwx|wxy|xyz|"
                r"012|123|234|345|456|567|678|789|"
                r"qwe|wer|ert|rty|tyu|yui|uio|iop|"
                r"asd|sdf|dfg|fgh|ghj|hjk|jkl|"
                r"zxc|xcv|cvb|vbn|bnm)",
                password.lower()
            )),
            "No sequential patterns (abc, 123, qwerty...)",
        ),
    }

    # Calculate total score
    score = sum(
        SCORE_WEIGHTS.get(key, 0)
        for key, (passed, _) in checks.items()
        if passed
    )

    return {
        "score": min(score, 100),
        "checks": checks,
    }


def get_score_label(score: int) -> tuple[str, str]:
    """
    Returns a human-readable label and colour key for the score.

    Args:
        score: Integer 0-100.

    Returns:
        (label, colour_key) e.g. ("STRONG", "green")
    """
    if score >= 80:
        return ("STRONG",    "green")
    if score >= 60:
        return ("MODERATE",  "yellow")
    if score >= 40:
        return ("WEAK",      "yellow")
    return              ("VERY WEAK",   "red")


def get_risk_level(breach_count, score: int) -> tuple[str, str, str]:
    """
    Determines overall risk based on breach count + local strength score.

    Args:
        breach_count: int (times found in breaches) or None (API unavailable).
        score: Strength score 0-100.

    Returns:
        (label, colour_key, explanation)
    """
    if breach_count is None:
        if score < 40:
            return ("HIGH",    "red",    "API unavailable — password is also locally weak")
        return     ("UNKNOWN", "yellow", "API unavailable — using local strength only")

    if breach_count > 1_000_000:
        return ("CRITICAL", "red",    f"Exposed {breach_count:,}× — change immediately everywhere")
    if breach_count > 100_000:
        return ("CRITICAL", "red",    f"Exposed {breach_count:,}× — extremely dangerous")
    if breach_count > 10_000:
        return ("HIGH",     "red",    f"Exposed {breach_count:,}× — change now")
    if breach_count > 1_000:
        return ("HIGH",     "red",    f"Exposed {breach_count:,}× — very unsafe")
    if breach_count > 0:
        return ("MODERATE", "yellow", f"Exposed {breach_count:,}× — do not reuse this password")
    if score < 40:
        return ("MODERATE", "yellow", "Not breached but password is very weak")
    if score < 70:
        return ("LOW",      "yellow", "Not breached — consider using a stronger password")
    return     ("SAFE",     "green",  "Not found in known breaches — strong password ✓")