import hashlib

def shal_hash(password: str) -> str:
    """Hash the password using SHA-1 and return the hexadecimal digest."""
    return hashlib.sha1(password.encode("utf-8")).hexdigest().upper()

def split_hash(sha1_hash: str) -> tuple[str, str]:
    """Split the SHA-1 hash into prefix (first 5 chars) and suffix (remaining chars)."""
    return sha1_hash[:5], sha1_hash[5:]
