#!/usr/bin/env python3
"""Check common response security headers on an HTTPS URL."""
import argparse
import urllib.error
import urllib.request

CHECKS = {
    "strict-transport-security": "Helps browsers keep using HTTPS after a secure visit.",
    "content-security-policy": "Can limit where scripts and other page resources load from.",
    "x-content-type-options": "Should commonly be `nosniff`.",
    "referrer-policy": "Controls how much referrer information is sent.",
    "permissions-policy": "Can restrict access to browser features.",
    "x-frame-options": "Legacy framing protection; CSP frame-ancestors is the modern control.",
}

def missing_headers(headers):
    normalized = {key.lower(): value for key, value in headers.items()}
    return [key for key in CHECKS if not normalized.get(key)]

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("url", help="public HTTPS page you own or have permission to inspect")
    ap.add_argument("--timeout", type=float, default=8)
    args = ap.parse_args()
    if not args.url.lower().startswith("https://"):
        ap.error("URL must start with https://")
    request = urllib.request.Request(args.url, headers={"User-Agent": "HeaderCheck/1.0 (educational)"}, method="GET")
    try:
        with urllib.request.urlopen(request, timeout=args.timeout) as response:
            headers = dict(response.headers.items())
            print(f"HTTP {response.status} — {response.geturl()}")
    except (urllib.error.URLError, TimeoutError, ValueError) as exc:
        ap.error(f"request failed: {exc}")
    missing = set(missing_headers(headers))
    normalized = {key.lower(): value for key, value in headers.items()}
    for key, explanation in CHECKS.items():
        value = normalized.get(key)
        print(f"{'MISSING' if key in missing else 'PRESENT'} {key}" + (f" — {explanation}" if key in missing else f": {value}"))
    print("A header check is a narrow review, not a complete web security assessment.")

if __name__ == "__main__":
    main()
