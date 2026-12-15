#!/usr/bin/env python3
"""Create or verify a SHA-256 manifest for regular files below a directory."""
import argparse
import hashlib
import json
from pathlib import Path

def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def collect(root: Path, manifest: Path) -> dict[str, str]:
    result = {}
    for p in sorted(root.rglob("*")):
        if p.is_symlink() or not p.is_file() or p.resolve() == manifest.resolve():
            continue
        result[p.relative_to(root).as_posix()] = digest(p)
    return result

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("mode", choices=("create", "check"))
    ap.add_argument("directory", type=Path)
    ap.add_argument("--manifest", type=Path, default=Path("integrity-manifest.json"))
    args = ap.parse_args()
    root = args.directory.resolve()
    if not root.is_dir():
        ap.error("directory must exist")
    manifest = args.manifest.resolve()
    if args.mode == "create":
        data = {"algorithm": "sha256", "files": collect(root, manifest)}
        manifest.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print(f"Recorded {len(data['files'])} files in {manifest}")
        print("Keep a trusted copy of the manifest separate from the checked directory.")
        return
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
        expected = data["files"]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        ap.error(f"cannot read a valid manifest: {exc}")
    actual = collect(root, manifest)
    changed = sorted(k for k in expected.keys() & actual.keys() if expected[k] != actual[k])
    missing = sorted(expected.keys() - actual.keys())
    added = sorted(actual.keys() - expected.keys())
    for label, paths in (("CHANGED", changed), ("MISSING", missing), ("NEW", added)):
        for path in paths:
            print(f"{label}: {path}")
    if not (changed or missing or added):
        print(f"OK: all {len(expected)} recorded files match")
    else:
        print(f"Review needed: {len(changed)} changed, {len(missing)} missing, {len(added)} new")

if __name__ == "__main__":
    main()
