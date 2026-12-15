#!/usr/bin/env python3
"""Report world-writable files and broadly accessible SSH key files."""
import argparse
import os
import stat
from pathlib import Path

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", type=Path, help="folder you own or are authorized to audit")
    args = ap.parse_args()
    root = args.directory.resolve()
    if not root.is_dir():
        ap.error("directory must exist")
    findings = 0
    for parent, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = [d for d in dirs if not (Path(parent) / d).is_symlink()]
        for name in files:
            p = Path(parent) / name
            try:
                if p.is_symlink():
                    continue
                mode = stat.S_IMODE(p.stat().st_mode)
            except OSError:
                continue
            reasons = []
            if mode & stat.S_IWOTH:
                reasons.append("world-writable")
            if ".ssh" in p.parts and ("id_" in p.name or p.name.endswith(".pem")) and mode & 0o077:
                reasons.append("SSH/private-key-like file accessible to group/others")
            if reasons:
                findings += 1
                print(f"{p}: {mode:04o}: {', '.join(reasons)}")
    print(f"Review flagged paths manually: {findings}")
    print("This reports only selected permission patterns; do not auto-change permissions without checking ownership and purpose.")

if __name__ == "__main__":
    main()
