#!/usr/bin/env python3
"""Summarize failed authentication entries from a supplied text log."""
import argparse
import re
from collections import Counter
from pathlib import Path

PATTERNS = (re.compile(r"Failed password for (?:invalid user )?(\S+) from ([0-9a-fA-F:.]+)"),
            re.compile(r"authentication failure.*?rhost=([0-9a-fA-F:.]+).*?user=(\S+)", re.I))

def summarize(lines):
    sources, users, count = Counter(), Counter(), 0
    for line in lines:
        match = PATTERNS[0].search(line)
        if match:
            user, source = match.group(1), match.group(2)
        else:
            match = PATTERNS[1].search(line)
            if not match:
                continue
            source, user = match.group(1), match.group(2)
        count += 1
        sources[source] += 1
        users[user] += 1
    return count, sources, users

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("log", type=Path, help="log file you are authorized to review")
    ap.add_argument("--top", type=int, default=10, help="number of top sources to show")
    args = ap.parse_args()
    with args.log.open(encoding="utf-8", errors="replace") as stream:
        count, sources, users = summarize(stream)
    print(f"Matched failed-authentication entries: {count}")
    print("Top source addresses:")
    for item, n in sources.most_common(max(0, args.top)):
        print(f"  {item}: {n}")
    print("Top usernames:")
    for item, n in users.most_common(max(0, args.top)):
        print(f"  {item}: {n}")
    print("Counts summarize this file only; confirm context before taking action.")

if __name__ == "__main__":
    main()
