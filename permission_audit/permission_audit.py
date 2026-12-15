#!/usr/bin/env python3
"""Report world-writable files and broadly accessible SSH key files."""
import argparse
import os
import stat
from pathlib import Path

def audit_directory(root: Path):
    findings = []
    for parent, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = [d for d in dirs if not (Path(parent) / d).is_symlink()]
        for name in files:
            path = Path(parent) / name
            try:
                if path.is_symlink():
                    continue
                mode = stat.S_IMODE(path.stat().st_mode)
            except OSError:
                continue
            reasons = []
            if mode & stat.S_IWOTH:
                reasons.append("world-writable")
            if ".ssh" in path.parts and ("id_" in path.name or path.name.endswith(".pem")) and mode & 0o077:
                reasons.append("SSH/private-key-like file accessible to group/others")
            if reasons:
                findings.append((path, mode, reasons))
    return findings

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", type=Path, help="folder you own or are authorized to audit")
    args = ap.parse_args()
    root = args.directory.resolve()
    if not root.is_dir():
        ap.error("directory must exist")
    findings = audit_directory(root)
    for path, mode, reasons in findings:
        print(f"{path}: {mode:04o}: {', '.join(reasons)}")
    print(f"Review flagged paths manually: {len(findings)}")
    print("This reports only selected permission patterns; do not auto-change permissions without checking ownership and purpose.")

if __name__ == "__main__":
    main()
