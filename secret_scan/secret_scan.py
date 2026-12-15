#!/usr/bin/env python3
"""Find likely secret patterns in text files and redact the matched values."""
import argparse
import re
from pathlib import Path

RULES = {
    "AWS access key": re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    "GitHub token": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b"),
    "private key block": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "generic assignment": re.compile(r"(?i)\b(?:api[_-]?key|secret|token|password)\s*[:=]\s*[\"']?([^\s\"']{12,})"),
}
SKIP = {".git", ".venv", "venv", "node_modules", "__pycache__"}

def scan_text(text):
    findings = []
    for number, line in enumerate(text.splitlines(), 1):
        for label, pattern in RULES.items():
            if pattern.search(line):
                if label == "private key block":
                    redacted = "[REDACTED PRIVATE KEY MATERIAL]"
                else:
                    redacted = pattern.sub("[REDACTED]", line[:240])
                findings.append((number, label, redacted))
    return findings

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path", type=Path, help="file or directory to scan locally")
    ap.add_argument("--max-bytes", type=int, default=1_000_000, help="skip larger files")
    args = ap.parse_args()
    files = [args.path] if args.path.is_file() else [p for p in args.path.rglob("*") if p.is_file() and not (SKIP & set(p.parts))]
    findings = 0
    for file in files:
        try:
            if file.is_symlink() or file.stat().st_size > args.max_bytes:
                continue
            content = file.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            continue
        for number, label, redacted in scan_text(content):
            findings += 1
            print(f"{file}:{number}: possible {label}: {redacted}")
    print(f"Possible matches: {findings}. Review locally; matches can be false positives.")
    if findings:
        print("If a real credential was exposed, revoke/rotate it; deleting the line alone may not remove history.")

if __name__ == "__main__":
    main()
