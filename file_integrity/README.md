# File Integrity

Record and compare SHA-256 digests for regular files below a directory. The tool skips symlinks and reports changed, removed, and added files.

```sh
python file_integrity.py create ./important-folder --manifest ./baseline.json
python file_integrity.py check ./important-folder --manifest ./baseline.json
```

For a quick demo, create a folder with a text file, run `create`, edit that file, then run `check` to see a `CHANGED` finding.

Store the manifest somewhere protected and separate. Anyone who can alter both the files and manifest can hide changes; this is a change detector, not an authenticated backup.
