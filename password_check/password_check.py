#!/usr/bin/env python3
"""Explain basic password strength signals. Input is never stored."""
import getpass
import math
import string

COMMON = {"password", "password123", "12345678", "qwerty123", "letmein", "admin123", "iloveyou"}

def assess(value: str) -> tuple[int, list[str]]:
    notes = []
    if len(value) < 12:
        notes.append("Use at least 12 characters; a longer passphrase is easier to remember.")
    if value.lower() in COMMON:
        notes.append("This exact value is on a tiny built-in list of common examples.")
    if len(set(value)) <= 2 and value:
        notes.append("The value repeats very few characters.")
    pools = sum(bool(any(c in group for c in value)) for group in
                (string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation, " "))
    if pools <= 1:
        notes.append("Mixing words or character types can make guessing harder.")
    # This is a rough educational estimate, not an offline cracking simulation.
    alphabet = sum((26, 26, 10, 32, 1)[i] for i, group in enumerate(
        (string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation, " "))
        if any(c in group for c in value))
    bits = len(value) * math.log2(max(alphabet, 1))
    score = min(100, max(0, round(bits * 1.15) - len(notes) * 12))
    if not notes:
        notes.append("No obvious basic weakness found. This score cannot detect reuse or breached passwords.")
    return score, notes

def main():
    secret = getpass.getpass("Password (hidden; not saved): ")
    score, notes = assess(secret)
    print(f"Rough strength signal: {score}/100")
    for note in notes:
        print(f"- {note}")
    print("Use a unique password stored in a reputable password manager; never share it here.")

if __name__ == "__main__":
    main()
