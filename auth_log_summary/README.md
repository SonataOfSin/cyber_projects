# Auth Log Summary

Summarize common SSH/PAM failed-login lines from a text log. It prints counts by source address and attempted username; it does not block addresses or change system settings.

```sh
python auth_log_summary.py /path/to/auth.log
```

Use a copy of a log you are authorized to review. Log formats vary, and this starter parser intentionally recognizes only a couple of common patterns.
