# Permission Audit

Walk a chosen folder without following symlinks and report world-writable files plus broadly accessible SSH/private-key-like files under `.ssh`.

```sh
python permission_audit.py "$HOME/.ssh"
```

The script only reports. Review ownership, intended access, and backups before changing permissions; it does not attempt automatic repairs.
