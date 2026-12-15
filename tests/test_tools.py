import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for folder in ("password_check", "file_integrity", "auth_log_summary", "header_check", "secret_scan", "permission_audit", "url_clues"):
    sys.path.insert(0, str(ROOT / folder))

import auth_log_summary
import file_integrity
import header_check
import password_check
import permission_audit
import secret_scan
import url_clues


class ToolTests(unittest.TestCase):
    def test_password_strength_responds_to_length(self):
        short, _ = password_check.assess("password")
        long, _ = password_check.assess("violet-planet-copper-lantern")
        self.assertGreater(long, short)

    def test_integrity_manifest_detects_content_change_and_new_file(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "files"
            root.mkdir()
            target = root / "note.txt"
            target.write_text("before", encoding="utf-8")
            manifest = Path(temp) / "manifest.json"
            baseline = file_integrity.collect(root, manifest)
            target.write_text("after", encoding="utf-8")
            (root / "new.txt").write_text("new", encoding="utf-8")
            current = file_integrity.collect(root, manifest)
            self.assertNotEqual(baseline["note.txt"], current["note.txt"])
            self.assertIn("new.txt", current)

    def test_auth_log_summary_counts_source_and_user(self):
        lines = ["Failed password for invalid user guest from 192.0.2.10 port 22 ssh2"]
        count, sources, users = auth_log_summary.summarize(lines)
        self.assertEqual(count, 1)
        self.assertEqual(sources["192.0.2.10"], 1)
        self.assertEqual(users["guest"], 1)

    def test_header_check_ignores_header_name_case(self):
        missing = header_check.missing_headers({"Content-Security-Policy": "default-src 'self'"})
        self.assertNotIn("content-security-policy", missing)
        self.assertIn("strict-transport-security", missing)

    def test_secret_scanner_redacts_match(self):
        findings = secret_scan.scan_text("AWS_ACCESS_KEY_ID=AKIAABCDEFGHIJKLMNOP")
        self.assertTrue(findings)
        self.assertNotIn("AKIAABCDEFGHIJKLMNOP", findings[0][2])

    def test_permission_audit_reports_world_writable_file(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "public.txt"
            target.write_text("demo", encoding="utf-8")
            target.chmod(0o666)
            findings = permission_audit.audit_directory(Path(temp))
            self.assertEqual(len(findings), 1)
            self.assertIn("world-writable", findings[0][2])

    def test_url_clues_identifies_userinfo(self):
        clues = url_clues.analyze("https://example.com@evil.example/login")
        self.assertTrue(any("user-info" in clue for clue in clues))


if __name__ == "__main__":
    unittest.main()
