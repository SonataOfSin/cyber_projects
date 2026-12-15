# Secret Scan

Search a local file or folder for a few common credential patterns. Matching text is redacted in output, files are read locally, and nothing is sent over a network.

```sh
python secret_scan.py ./my-project
```

Safe demo: put `API_KEY=demo-not-a-real-secret-123` in a temporary text file, then scan that file. The printed value is redacted.

This is a starter scanner with false positives and gaps. Do not paste real credentials into issues or screenshots. Revoke and rotate any credential that was exposed.
