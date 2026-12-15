# Password Check

A tiny interactive password-strength explainer. It reads input with hidden terminal entry and keeps it in memory only for the duration of the process. It makes no network requests and does not check breached-password databases.

```sh
python password_check.py
```

Example: enter a long, unique passphrase when prompted. The input stays hidden as you type; the tool prints a rough score and improvement notes.

The score is a rough learning aid, not a security guarantee. Prefer a unique, randomly generated password from a password manager; enable MFA where available.
