import time
from typing import Optional

from core.hasher import shal_hash, split_hash
from config.settings import HIBP_API_URL, REQUEST_TIMEOUT, REQUEST_HEADERS
from ui.display import log

try:
    import requests
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False

def check_hibp(password: str) -> Optional[int]:
    if not HAS_REQUESTS:
        log("'requests' library not found. Please install it requests","warn")
        log("skipping breach check - running offine analysis only.","warn")
        return None
    
    log("computing SHA-1 hash locally...", "gray")
    full_hash = shal_hash(password)
    prefix, suffix = split_hash(full_hash)
    time.sleep(0.5)  # Simulate processing time

    log(f"hash prefix (sent to API): {prefix} | suffix (stays local): {'.' *35}")
    log(f"Querying HIBP API → GET /range/{prefix}", "grey")
    time.sleep(0.1)

    try:
        response = requests.get(
            f"{HIBP_API_URL}/{prefix}",
            headers=REQUEST_HEADERS,
            timeout=REQUEST_TIMEOUT
        )
        response.raise_for_status()

    except requests.exceptions.ConnectionError:
        log("No internet connection — running offline analysis only.", "warn")
        return None
    except requests.exceptions.Timeout:
        log(f"API timed out after {REQUEST_TIMEOUT}s — running offline analysis only.", "warn")
        return None
    except requests.exceptions.RequestException as exc:
        log(f"API error ({exc}) — running offline analysis only.", "warn")
        return None
    
    lines = response.text.strip().splitlines()
    log(f"API returned {len(lines):,} candidate hash suffixes. Scanning locally...", "grey")
    time.sleep(0.1)

    for line in lines:
        parts = line.split(":")
        if len(parts) == 2 and parts[0].upper() == suffix:
            return int(parts[1].strip())
    return 0