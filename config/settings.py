"""
settings.py
───────────
All configuration constants for the application.

WHY A SEPARATE SETTINGS FILE?
  Magic numbers and strings scattered across your code are hard to maintain.
  If the API URL changes, you'd have to hunt through 5 files to fix it.
  Keeping everything here means one place to update.

  This is a common Python pattern — also used in Django, Flask, etc.
"""

# ── HaveIBeenPwned API ────────────────────────────────────────────────────────

# Base URL for the HIBP range API (do not include the trailing slash)
HIBP_API_URL = "https://api.pwnedpasswords.com/range"

# Seconds to wait before giving up on the API call
REQUEST_TIMEOUT = 8

# HTTP headers to include with the API request
REQUEST_HEADERS = {
    "User-Agent":   "PasswordBreachIntel/1.0",
    "Add-Padding":  "true",  # Ask HIBP to pad responses (makes traffic analysis harder)
}

# ── Strength scoring weights ──────────────────────────────────────────────────
# Each key maps to a check in strength.py
# Values represent how many points that check contributes (total = 100)

SCORE_WEIGHTS = {
    "length_8":    5,
    "length_12":   15,
    "length_16":   10,
    "uppercase":   10,
    "lowercase":   10,
    "digit":       10,
    "special":     20,
    "no_common":   10,
    "no_repeat":   5,
    "no_sequence": 5,
}

# ── Common passwords list ─────────────────────────────────────────────────────
# These are checked against the lowercased password.
# Source: rockyou, Have I Been Pwned top passwords.

COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123", "monkey",
    "1234567", "letmein", "trustno1", "dragon", "baseball", "iloveyou",
    "master", "sunshine", "ashley", "bailey", "passw0rd", "shadow",
    "123123", "654321", "superman", "qazwsx", "michael", "football",
    "welcome", "admin", "login", "hello", "password1", "princess",
    "password123", "1234", "12345", "123456789", "test", "admin123",
    "root", "pass", "guest", "changeme", "secret", "password!",
}