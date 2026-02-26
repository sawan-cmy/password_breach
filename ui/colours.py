"""
colours.py
──────────
ANSI escape codes for colouring terminal output.

HOW ANSI CODES WORK:
  When a terminal sees "\033[91m", it switches text colour to red.
  "\033[0m" resets back to default.
  These are invisible characters — the terminal interprets them as commands.

  Format: \033[{code}m
    \033  = ESC character (escape)
    [     = opening bracket
    code  = the style/colour number
    m     = end of the command

COLOUR NUMBERS:
  90 = dark grey     91 = red       92 = green
  93 = yellow        94 = blue      95 = magenta
  96 = cyan          97 = white

STYLE NUMBERS:
  0 = reset (back to normal)
  1 = bold
  2 = dim
"""

# ── Reset ─────────────────────────────────────────────────────────────────────
RESET   = "\033[0m"
BOLD    = "\033[1m"
DIM     = "\033[2m"

# ── Colours ───────────────────────────────────────────────────────────────────
RED     = "\033[91m"
YELLOW  = "\033[93m"
GREEN   = "\033[92m"
CYAN    = "\033[96m"
BLUE    = "\033[94m"
MAGENTA = "\033[95m"
WHITE   = "\033[97m"
GREY    = "\033[90m"

# ── Colour map (string key → ANSI code, used by display.py) ──────────────────
COLOUR_MAP = {
    "red":     RED,
    "yellow":  YELLOW,
    "green":   GREEN,
    "cyan":    CYAN,
    "blue":    BLUE,
    "magenta": MAGENTA,
    "white":   WHITE,
    "grey":    GREY,
    "bold":    BOLD,
    "dim":     DIM,
}

# ── Log level colours ─────────────────────────────────────────────────────────
LOG_COLOURS = {
    "grey":   GREY,
    "info":   WHITE,
    "warn":   YELLOW,
    "danger": RED,
    "good":   GREEN,
    "system": CYAN,
}


def col(text: str, *codes: str) -> str:
    """
    Wraps text in ANSI colour/style codes.

    Args:
        text:  The string to colour.
        codes: One or more ANSI code strings (e.g. RED, BOLD).

    Returns:
        Coloured string that resets after the text.

    Example:
        col("DANGER", RED, BOLD)  → prints "DANGER" in bold red
    """
    return "".join(codes) + str(text) + RESET