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

## AI security and red-team labs

These separate beginner projects use mock or synthetic data and run locally:

| Project | Demonstrates |
|---|---|
| [AI Prompt Injection Playground](https://github.com/SonataOfSin/ai-prompt-injection-playground) | A toy RAG app comparing naive and trust-boundary-aware handling of injected text |
| [AI Red Team Mini Harness](https://github.com/SonataOfSin/ai-red-team-mini-harness) | JSON test cases, a mock model adapter, and a small results report |
| [Agent Permission Sandbox](https://github.com/SonataOfSin/agent-permission-sandbox) | Application-side allowlists and approval checks for simulated agent tools |
| [RAG Poisoning Lab](https://github.com/SonataOfSin/rag-poisoning-lab) | Retrieval provenance and trust labels for fictional documents |
| [LLM Output Safety Checker](https://github.com/SonataOfSin/llm-output-safety-checker) | Static checks and safe HTML escaping for sample model output |
| [Synthetic Data Leak Detector](https://github.com/SonataOfSin/synthetic-data-leak-detector) | Detection of planted synthetic canary values in local text |

These are educational demonstrations, not production security controls or evaluations of a real model.

## Requirements

- Python 3.10 or newer
- No third-party packages

## Project layout

Each tool lives in its own folder with its own README and can be copied or extended independently. The scripts do not upload scanned file contents, passwords, or logs.

## Run the checks

```sh
python -m unittest discover -s tests -v
```
