# Permission Audit

Walk a chosen folder without following symlinks and report world-writable files plus broadly accessible SSH/private-key-like files under `.ssh`.

```sh
python permission_audit.py "$HOME/.ssh"
```

To see a finding without touching your real keys, create a temporary folder with a file, set it to mode `666` (`chmod 666 ./demo-folder/example.txt`), then scan that folder.

The script only reports. Review ownership, intended access, and backups before changing permissions; it does not attempt automatic repairs.
