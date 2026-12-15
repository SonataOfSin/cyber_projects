#!/usr/bin/env python3
"""Explain URL characteristics that can be useful during phishing triage."""
import argparse
import ipaddress
from urllib.parse import urlsplit

SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "is.gd", "buff.ly", "ow.ly"}

def analyze(value: str) -> list[str]:
    candidate = value if "://" in value else "https://" + value
    parsed = urlsplit(candidate)
    host = (parsed.hostname or "").lower().rstrip(".")
    clues = []
    if parsed.scheme != "https": clues.append(f"Uses {parsed.scheme or 'no'} scheme rather than HTTPS.")
    if parsed.username or parsed.password: clues.append("Contains user-info before the host, which can disguise the destination.")
    try:
        ipaddress.ip_address(host)
        clues.append("Uses an IP address as the host instead of a domain name.")
    except ValueError:
        pass
    if host in SHORTENERS: clues.append("Uses a known URL-shortening domain, so the final destination is hidden.")
    if host.startswith("xn--") or ".xn--" in host: clues.append("Contains an internationalized/punycode domain; inspect for lookalike characters.")
    if host.count(".") >= 4: clues.append("Has many subdomain levels; read the registered domain from right to left.")
    if "%" in (parsed.path + parsed.query) or "@" in parsed.netloc:
        clues.append("Contains encoded or delimiter characters; inspect the parsed host carefully.")
    if not clues: clues.append("No simple red flags found by these checks; that does not establish that the URL is safe.")
    return clues

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("url", help="URL to inspect locally; it will not be opened")
    args = ap.parse_args()
    parsed = urlsplit(args.url if "://" in args.url else "https://" + args.url)
    print(f"Parsed host: {parsed.hostname or '(none)'}")
    for clue in analyze(args.url): print(f"- {clue}")
    print("This offline heuristic is not a reputation check. Do not open suspicious links to test them.")

if __name__ == "__main__":
    main()
