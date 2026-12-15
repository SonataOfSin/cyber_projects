# URL Clues

Inspect a URL string offline and explain a few phishing-relevant signals. The script does not resolve DNS, visit the site, or submit the URL to a third party.

```sh
python url_clues.py 'https://example.com/login'
```

Signals are heuristics, not a verdict. A URL with no listed clues may still be malicious; use trusted reporting and safe browsing procedures.
