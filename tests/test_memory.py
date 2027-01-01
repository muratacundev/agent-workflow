"""Run with python -B -m unittest discover -s tests."""

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


INSTALL = Path(__file__).resolve().parents[1] / "skills/check/scripts/install.py"
PRIVATE = ("--private", "Turkish", "English")
CHECK = "--check-memory"
MIGRATE = "--migrate-memory"


class MemoryTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.project = Path(work.name) / "sample"
        self.notes = self.project.with_name("sample-internal")
        for folder in (self.project, self.notes):
            subprocess.run(["git", "init", "-q", folder], check=True)
        self.old = self.notes / "PROJECT_DECISIONS.md"
        self.new = self.notes / "PROJECT_MEMORY.md"
        self.handoff = self.notes / "HANDOFF.md"

    def run_helper(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, "-I", INSTALL, *args], cwd=self.project,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )
        self.assertEqual(result.returncode == 0, success, result.stdout)
        self.assertNotIn(b"PRIVATE_SAMPLE", result.stdout)
        return result.stdout

    def test_new_project_and_repeated_setup(self):
        self.run_helper()
        self.assertFalse(self.new.exists())
        self.assertFalse((self.project / self.new.name).exists())
        self.run_helper(*PRIVATE)
        self.assertFalse(self.old.exists())
        self.assertEqual(
            re.findall(r"^## (.+)$", self.new.read_text(encoding="utf8"), re.M),
            ["Project overview", "Product decisions", "Technical decisions",
             "Preferences and conventions", "Knowledge and lessons learned",
             "Known issues and limitations", "Future ideas", "Open questions"],
        )
        handoff = self.handoff.read_text(encoding="utf8")
        self.assertIn(self.new.name, handoff)
        self.assertIn("conversation_language = Turkish", handoff)
        self.new.write_bytes(b"PRIVATE_SAMPLE")
        self.run_helper(*PRIVATE)
        self.assertEqual(self.new.read_bytes(), b"PRIVATE_SAMPLE")
        self.assertIn(self.new.name.encode(), self.run_helper(CHECK))

    def test_transfer_preserves_the_actual_working_file(self):
        self.old.write_bytes(b"staged decision\n")
        subprocess.run(["git", "add", self.old.name], cwd=self.notes, check=True)
        original = (
            "\ufeff# PRIVATE_SAMPLE\r\n## Current decisions\r\n### Ödeme\r\n"
            "- İstisna — \"₺\"\n<!-- approval -->\n## Open questions\n"
            "[Evidence](local.md#heading)\n## Custom section\nUncommitted"
        ).encode()
        self.old.write_bytes(original)
        self.handoff.write_bytes(b"setup = ready\nPRIVATE_SAMPLE")
        self.assertIn(self.old.name.encode(), self.run_helper(CHECK))
        self.run_helper(*PRIVATE, success=False)
        self.assertFalse(self.new.exists())
        self.assertFalse((self.notes / "AGENTS.md").exists())
        self.assertEqual(self.old.read_bytes(), original)
        self.run_helper(MIGRATE)
        self.assertFalse(self.old.exists())
        self.assertEqual(self.new.read_bytes(), original)
        self.run_helper(MIGRATE)
        self.run_helper(*PRIVATE)
        self.assertEqual(self.new.read_bytes(), original)
        self.assertEqual(self.handoff.read_bytes(), b"setup = ready\nPRIVATE_SAMPLE")
        staged = subprocess.check_output(["git", "show", ":" + self.old.name], cwd=self.notes)
        self.assertEqual(staged, b"staged decision\n")

    def test_conflict_never_overwrites_either_file(self):
        self.old.write_bytes(b"PRIVATE_SAMPLE old")
        self.new.write_bytes(b"PRIVATE_SAMPLE new")
        for args in [(CHECK,), (MIGRATE,), PRIVATE]:
            self.run_helper(*args, success=False)
            self.assertEqual(self.old.read_bytes(), b"PRIVATE_SAMPLE old")
            self.assertEqual(self.new.read_bytes(), b"PRIVATE_SAMPLE new")
        self.assertFalse(self.handoff.exists())

    def test_missing_record_does_not_hide_a_pending_deletion(self):
        self.run_helper(MIGRATE, success=False)
        self.old.write_bytes(b"PRIVATE_SAMPLE")
        subprocess.run(["git", "add", self.old.name], cwd=self.notes, check=True)
        self.old.unlink()
        self.run_helper(*PRIVATE, success=False)
        self.assertFalse(self.new.exists())

    def test_unsafe_destination_or_ignored_memory_stops_before_rename(self):
        self.old.write_bytes(b"PRIVATE_SAMPLE")
        self.new.mkdir()
        self.run_helper(MIGRATE, success=False)
        self.new.rmdir()
        (self.notes / ".gitignore").write_text(self.new.name, encoding="utf8")
        self.run_helper(MIGRATE, success=False)
        self.assertEqual(self.old.read_bytes(), b"PRIVATE_SAMPLE")
        self.assertFalse(self.new.exists())

    def test_no_access_outside_a_separate_private_git_root(self):
        self.old.write_bytes(b"PRIVATE_SAMPLE")
        (self.notes / ".git").rename(self.notes / "disabled-git")
        self.run_helper(CHECK, success=False)
        self.run_helper(MIGRATE, success=False)
        self.assertEqual(self.old.read_bytes(), b"PRIVATE_SAMPLE")
        self.assertFalse(self.new.exists())
