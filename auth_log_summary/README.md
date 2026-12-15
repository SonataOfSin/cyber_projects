# Auth Log Summary

Summarize common SSH/PAM failed-login lines from a text log. It prints counts by source address and attempted username; it does not block addresses or change system settings.

```sh
python auth_log_summary.py /path/to/auth.log
```

Example fixture (save as `sample-auth.log`, then run the command above):

```text
Jul  1 12:00:00 host sshd[100]: Failed password for invalid user guest from 192.0.2.10 port 5000 ssh2
Jul  1 12:01:00 host sshd[101]: Failed password for admin from 192.0.2.10 port 5001 ssh2
```

Use a copy of a log you are authorized to review. Log formats vary, and this starter parser intentionally recognizes only a couple of common patterns.
