import string
import secrets
import re

from config.wordlist import WORDLIST

def generate_password(length: int = 20) -> str:
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+[]{}|;:,.<>?/~`"
    while True:
        password = "".join(secrets.choice(alphabet) for _ in range(length))

        has_upper = bool(re.search(r"[A-Z]", password))
        has_lower = bool(re.search(r"[a-z]", password))
        has_digit = bool(re.search(r"\d", password))
        has_special = bool(re.search(r"[^A-Za-z0-9]", password))

        if all([has_upper, has_lower, has_digit, has_special]):
            return password
        
def generate_passphrase(num_words: int = 4) -> str:
    words = [secrets.choice(WORDLIST) for _ in range(num_words)]
    separators = secrets.choice("-_.")
    numbers = secrets.randbelow(9000) + 1000  # 4-digit number
    return f"{separators.join(words)}{separators}{numbers}"