# Defensive Security Starter Kit

[![Tests](https://github.com/SonataOfSin/cyber_projects/actions/workflows/tests.yml/badge.svg)](https://github.com/SonataOfSin/cyber_projects/actions/workflows/tests.yml)

Seven small, local-first cybersecurity tools for learning and defensive use. They use Python's standard library and are designed to explain findings instead of claiming to prove that a system is safe.

## Tools

| Tool | Purpose | Start here |
|---|---|---|
| Password Check | Explain basic password strength signals without saving the input | `python password_check/password_check.py` |
| File Integrity | Record and compare SHA-256 hashes in a chosen folder | `python file_integrity/file_integrity.py --help` |
| Auth Log Summary | Summarize failed-login patterns in a supplied log | `python auth_log_summary/auth_log_summary.py --help` |
| Header Check | Inspect common security headers on a public HTTPS page | `python header_check/header_check.py --help` |
| Secret Scan | Find likely credentials in text files and redact matches | `python secret_scan/secret_scan.py --help` |
| Permission Audit | Report selected risky file permissions under a folder | `python permission_audit/permission_audit.py --help` |
| URL Clues | Explain suspicious URL characteristics offline | `python url_clues/url_clues.py --help` |

All tools are intentionally small and use only Python 3's standard library. Run them only on files, logs, and systems you own or are authorized to assess. Findings are educational signals, not a full security assessment.

## Requirements

- Python 3.10 or newer
- No third-party packages

## Project layout

Each tool lives in its own folder with its own README and can be copied or extended independently. The scripts do not upload scanned file contents, passwords, or logs.

## Run the checks

```sh
python -m unittest discover -s tests -v
```
