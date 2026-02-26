# 🔐 Password Breach Intelligence System

> A privacy-first CLI tool that checks whether your password has appeared in known data breaches — **without ever sending your full password to the internet.**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)
![Privacy](https://img.shields.io/badge/Privacy-K--Anonymity-blueviolet)

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔒 **Breach Detection** | Checks against 700M+ leaked passwords via HaveIBeenPwned API |
| 🧠 **Strength Analysis** | 10-criteria local scoring system (0–100 points) |
| 🛡️ **K-Anonymity** | Only 5 chars of your SHA-1 hash ever leave your machine |
| 🔑 **Password Generator** | Cryptographically secure random passwords (CSPRNG via `secrets`) |
| 🗣️ **Passphrase Generator** | Memorable multi-word passphrases with random separators |
| 📊 **Risk Assessment** | Combined breach + strength risk level (Safe / Moderate / High / Critical) |
| 🎨 **Colour Terminal UI** | Rich ANSI-coloured output with progress bars and checklists |
| 📴 **Offline Fallback** | Full strength analysis works even without internet |

---

## 🔬 How K-Anonymity Works

Your password is **never sent** to any server. Here's exactly what happens:

```
  Your Password
       │
       ▼
  SHA-1 Hash (locally, in memory)
  e.g.  "5BAA6..." (40 hex chars)
       │
       ├─── First 5 chars → sent to HIBP API  ──► GET /range/5BAA6
       │                                              │
       │                                         ~800 suffix matches returned
       │
       └─── Remaining 35 chars → checked locally against returned list
```

1. Your password is hashed with **SHA-1 locally** using Python's `hashlib` — it never touches disk.
2. Only the **first 5 hex characters** of that hash are sent to the [HaveIBeenPwned](https://haveibeenpwned.com/API/v3#PwnedPasswords) API.
3. HIBP responds with ~800 hash suffixes that share that prefix.
4. Your full hash suffix is matched **entirely offline** on your machine.
5. **Even HIBP's servers cannot determine what password you checked.**

---

## 🏗️ Project Structure

```
password_breach/
│
├── main.py              ← Entry point — orchestrates the full check loop
├── requirements.txt     ← Single dependency: requests
├── README.md            ← You are here
│
├── core/                ← Pure business logic (no printing, no I/O)
│   ├── hasher.py        ← SHA-1 hashing + prefix/suffix split
│   ├── hibp.py          ← HIBP API integration (k-anonymity range query)
│   ├── strength.py      ← 10-criteria strength scorer + risk level calculator
│   └── generator.py     ← Secure password & passphrase generation
│
├── ui/                  ← All terminal output lives here
│   ├── colours.py       ← ANSI escape codes + col() helper
│   ├── display.py       ← Every print/render function
│   └── prompts.py       ← User input (getpass for hidden typing)
│
├── config/              ← Constants and data — zero logic
│   ├── settings.py      ← API URL, timeout, score weights, common passwords list
│   └── wordlist.py      ← 60 curated words for passphrase generation
│
└── tests/               ← Unit test suite
    ├── test_hasher.py
    ├── test_strength.py
    └── test_generator.py
```

---

## 🚀 Quick Start

### Prerequisites
- Python **3.10 or higher**
- Internet connection *(for breach check — strength analysis works offline)*

### Installation

```bash
# 1. Clone the repo (or download and unzip)
git clone <your-repo-url>
cd password_breach

# 2. Create and activate a virtual environment
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

# 3. Install the one dependency
pip install -r requirements.txt

# 4. Run the tool
python main.py
```

---

## 💻 What You'll See

```
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║        🔐  PASSWORD BREACH INTELLIGENCE SYSTEM                   ║
║                                                                  ║
║        K-Anonymity · SHA-1 · HaveIBeenPwned API                 ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝

  ✦ Your password is NEVER transmitted in full.
  ✦ Only the first 5 chars of its SHA-1 hash leave your machine.
  ✦ This is called k-anonymity — even HIBP can't see your password.

Enter password: ••••••••••••••

  ────────────────────────────────────────────────────────────
  📊  RESULTS
  ────────────────────────────────────────────────────────────

  RISK LEVEL    SAFE
  Detail        Not found in known breaches — strong password ✓
  Breach hits   0 (not found)

  STRENGTH      Strong  (85/100)
  ████████████████████████████████░░░░░░░░  85/100

  ✓  At least 8 characters
  ✓  At least 12 characters
  ✓  Contains uppercase letter (A-Z)
  ...
```

---

## 📐 Strength Scoring System

The tool scores passwords across **10 criteria** for a total of 100 points:

| Check | Points | What It Tests |
|---|:---:|---|
| `length_8` | 5 | At least 8 characters |
| `length_12` | 15 | At least 12 characters |
| `length_16` | 10 | At least 16 characters |
| `uppercase` | 10 | Contains A–Z |
| `lowercase` | 10 | Contains a–z |
| `digit` | 10 | Contains 0–9 |
| `special` | 20 | Contains special character |
| `no_common` | 10 | Not a known common password |
| `no_repeat` | 5 | No repeated chars (`aaa`, `111`) |
| `no_sequence` | 5 | No sequential patterns (`abc`, `123`, `qwerty`) |

**Score ranges:**

| Score | Rating |
|:---:|---|
| 80–100 | 🟢 **Strong** |
| 60–79 | 🟡 **Moderate** |
| 40–59 | 🟠 **Weak** |
| 0–39 | 🔴 **Very Weak** |

---

## 🧪 Running the Tests

```bash
# Run all tests with verbose output (recommended)
python -m pytest tests/ -v

# Or with the built-in runner (no extra install needed)
python -m unittest discover -s tests -v
```

---

## 🔒 Security & Privacy Guarantee

- ✅ Your password is **never stored** anywhere — not in memory beyond the session, not in logs, not on disk.
- ✅ Your password is **never transmitted** in full — only a 5-char SHA-1 prefix.
- ✅ All password generation uses Python's `secrets` module (CSPRNG — cryptographically secure).
- ✅ HIBP lookups are **read-only range queries** — no account, no tracking.
- ✅ The tool works completely **offline** if no internet is available (breach check is skipped, strength analysis still runs).

---

## 🧱 Architecture & Design Principles

This project follows **strict layer separation**:

| Layer | Responsibility | Can Import From |
|---|---|---|
| `core/` | Pure logic — no I/O, no colour | `config/` only |
| `ui/` | All output — no business logic | `core/`, `config/` |
| `config/` | Raw data/constants — no logic | Nothing |
| `tests/` | Verifies correctness | `core/`, `config/` |
| `main.py` | Director — imports and orchestrates | Everything |

This means:
- You can test all of `core/` **without a terminal** being attached.
- You can swap the entire `ui/` layer (e.g., for a web UI) **without touching core logic**.
- `config/settings.py` is the **single source of truth** for all numeric constants.

---

## 📋 Requirements

```
requests>=2.28.0
```

Python standard library modules used: `hashlib`, `secrets`, `string`, `re`, `time`, `getpass`

---

## 📜 License

This project is licensed under the **MIT License** — free to use, modify, and distribute.

---

## 🙌 Acknowledgements

- [HaveIBeenPwned](https://haveibeenpwned.com) by Troy Hunt — for providing the Pwned Passwords API
- [K-Anonymity model](https://www.troyhunt.com/ive-just-launched-pwned-passwords-version-2/) for privacy-preserving breach lookups
