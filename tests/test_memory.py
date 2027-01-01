"""Run with python -B -m unittest discover -s tests."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / "skills/run/scripts/install.py"
TEMPLATES = ROOT / "templates/project-internal/project-memory"
PRIVATE = ("--private", "Turkish", "English")
CHECK = "--check-memory"
MIGRATE = "--migrate-memory"
SETTINGS = (
    b"## Project settings\r\n\r\n```ini\r\nsetup = ready\r\n"
    b"setup_verified_on = 2026-11-01\r\nconversation_language = Turkish\r\n"
    b"project_language = English\r\ncustom = retained\r\n```\r\n\r\n"
)
STATE = b"## Current work\nPRIVATE_SAMPLE\n## Latest test\nPassed\n## Next step\nResume"
TOPICS = {
    "Project architecture": "architecture.md",
    "Planned work": "planned-work.md",
    "Product decisions": "product-decisions.md",
    "Technical decisions": "technical-decisions.md",
    "Preferences and conventions": "preferences.md",
    "Knowledge and lessons learned": "lessons-learned.md",
    "Known issues and limitations": "known-issues.md",
    "Future ideas": "future-ideas.md",
    "Open questions": "open-questions.md",
}


class MemoryTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.project = Path(work.name) / "sample"
        self.notes = self.project.with_name("sample-internal")
        for folder in (self.project, self.notes):
            subprocess.run(["git", "init", "-q", folder], check=True)
        self.decisions = self.notes / "PROJECT_DECISIONS.md"
        self.memory = self.notes / "PROJECT_MEMORY.md"
        self.old_handoff = self.notes / "HANDOFF.md"
        self.config = self.notes / "agent-workflow-settings.md"
        self.folder = self.notes / "project-memory"
        self.overview = self.folder / "overview.md"
        self.handoff = self.folder / "handoff.md"

    def run_helper(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, "-I", INSTALL, *args], cwd=self.project,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )
        self.assertEqual(result.returncode == 0, success, result.stdout)
        self.assertNotIn(b"PRIVATE_SAMPLE", result.stdout)
        if not success:
            self.assertNotIn(b"Traceback", result.stdout)
        return result.stdout

    def snapshot(self):
        return {p.relative_to(self.notes): p.read_bytes() for p in self.notes.rglob("*.md")
                if ".git" not in p.parts and "disabled-git" not in p.parts}

    def test_new_setup_installs_all_eleven_files_and_preserves_existing_notes(self):
        self.run_helper()
        self.assertFalse(self.folder.exists())
        self.assertFalse((self.project / "project-memory").exists())
        self.run_helper(*PRIVATE)
        expected = {"handoff.md", "overview.md", *TOPICS.values()}
        self.assertEqual(set(self.snapshot()), {Path("AGENTS.md"), Path("agent-workflow-settings.md")} |
                         {Path("project-memory") / name for name in expected})
        self.assertEqual({p.name for p in TEMPLATES.glob("*.md")}, expected)
        guide = (self.notes / "AGENTS.md").read_text(encoding="utf8")
        for name in expected:
            self.assertIn(f"`{name}`", guide)
        for name in TOPICS.values():
            self.assertEqual((self.folder / name).read_bytes(), (TEMPLATES / name).read_text(
                encoding="utf8").encode())
        for value in (b"conversation_language = Turkish", b"project_language = English",
                      b"setup = pending", b"setup_verified_on ="):
            self.assertIn(value, self.config.read_bytes())
            self.assertNotIn(value, self.overview.read_bytes())
            self.assertNotIn(value, self.handoff.read_bytes())
        self.assertIn(b"All eleven memory files present", self.run_helper(CHECK))
        (self.folder / "preferences.md").write_bytes(b"PRIVATE_SAMPLE")
        before = self.snapshot()
        self.run_helper("--private", "Other", "Other")
        self.run_helper(MIGRATE)
        self.assertEqual(before, self.snapshot())

    def test_nine_to_eleven_adds_only_the_two_new_templates(self):
        self.folder.mkdir()
        added = {Path("project-memory") / name for name in ("architecture.md", "planned-work.md")}
        self.config.write_bytes(b"# Settings\r\n" + SETTINGS)
        (self.notes / "AGENTS.md").write_bytes(b"PRIVATE_SAMPLE")
        for path in TEMPLATES.glob("*.md"):
            if Path("project-memory") / path.name not in added:
                (self.folder / path.name).write_bytes(
                    b"\xef\xbb\xbf# PRIVATE_SAMPLE\r\n## Custom\n" + path.name.encode())
        before = self.snapshot()
        self.assertEqual(len(before), 11)
        report = self.run_helper(CHECK)
        for name in added:
            self.assertIn(name.name.encode(), report)
        self.assertEqual(before, self.snapshot())
        self.run_helper(MIGRATE)
        expected = before | {name: (TEMPLATES / name.name).read_bytes() for name in added}
        self.assertEqual(expected, self.snapshot())
        self.run_helper(MIGRATE)
        self.assertEqual(expected, self.snapshot())

    def test_custom_architecture_survives_missing_plan(self):
        self.folder.mkdir()
        self.config.write_bytes(SETTINGS)
        self.overview.write_bytes(b"# Custom overview")
        self.handoff.write_bytes(STATE)
        arch = self.folder / "architecture.md"
        arch.write_bytes(b"PRIVATE_SAMPLE")
        self.run_helper(MIGRATE)
        self.assertEqual(arch.read_bytes(), b"PRIVATE_SAMPLE")
        self.assertTrue((self.folder / "planned-work.md").is_file())

    def test_every_topic_and_handoff_migrate_once(self):
        self.old_handoff.write_bytes(b"# Project handoff\r\n\r\n" + SETTINGS + STATE)
        overview = b"# Project memory\n## Project overview\n### First testable version\nPRIVATE_SAMPLE\n"
        parts = {name: f"## {title}\r\n\r\n### Item\r\n{title} record\r\n".encode()
                 for title, name in TOPICS.items()}
        self.memory.write_bytes(overview + b"".join(parts.values()))
        before = self.snapshot()
        self.assertIn(self.memory.name.encode(), self.run_helper(CHECK))
        self.run_helper(*PRIVATE, success=False)
        self.assertEqual(before, self.snapshot())
        self.run_helper(MIGRATE)
        self.assertFalse(self.memory.exists())
        self.assertFalse(self.old_handoff.exists())
        self.assertEqual(self.handoff.read_bytes(), b"# Project handoff\r\n\r\n" + STATE)
        self.assertIn(SETTINGS, self.config.read_bytes())
        self.assertEqual(overview, self.overview.read_bytes())
        for name, block in parts.items():
            self.assertEqual((self.folder / name).read_bytes(), block)
        before = self.snapshot()
        self.run_helper(MIGRATE)
        self.assertEqual(before, self.snapshot())

    def test_legacy_decisions_use_working_bytes_and_keep_staged_content(self):
        self.decisions.write_bytes(b"staged decision\n")
        subprocess.run(["git", "add", self.decisions.name], cwd=self.notes, check=True)
        overview = "\ufeff# PRIVATE_SAMPLE\r\n## Purpose and users\r\nÖdeme\r\n".encode()
        entry = '## Current decisions\r\n### Ödeme\r\n- İstisna — "₺"\n<!-- approval -->\n'.encode()
        question = b"## Open questions\n[Evidence](local.md#heading)\n"
        custom = b"## Custom section\nUncommitted"
        self.decisions.write_bytes(overview + entry + question + custom)
        self.old_handoff.write_bytes(b"setup = ready\n" + STATE)
        self.run_helper(MIGRATE)
        self.assertFalse(self.decisions.exists())
        self.assertIn(overview, self.overview.read_bytes())
        self.assertIn(custom, self.overview.read_bytes())
        self.assertIn(b"setup = ready", self.config.read_bytes())
        self.assertNotIn(b"setup = ready", self.overview.read_bytes())
        self.assertEqual(self.handoff.read_bytes(), STATE)
        self.assertEqual((self.folder / "product-decisions.md").read_bytes(), entry)
        self.assertEqual((self.folder / "open-questions.md").read_bytes(), question)
        staged = subprocess.check_output(["git", "show", ":" + self.decisions.name], cwd=self.notes)
        self.assertEqual(staged, b"staged decision\n")

    def test_markdown_examples_duplicate_sections_and_custom_comments(self):
        self.old_handoff.write_bytes(SETTINGS + STATE)
        sample = (b"## Technical decisions\n```md\n## Future ideas\n```\n"
                  b"<!--\n## Preferences and conventions\n-->\n")
        second = b"## Technical decisions\nPRIVATE_SAMPLE"
        self.memory.write_bytes(sample + b"## Product decisions\n<!-- custom -->\n" + second)
        self.run_helper(MIGRATE)
        self.assertEqual((self.folder / "technical-decisions.md").read_bytes(), sample + second)
        self.assertIn(b"<!-- custom -->", (self.folder / "product-decisions.md").read_bytes())
        for name in ("future-ideas.md", "preferences.md"):
            self.assertEqual((self.folder / name).read_bytes(), (TEMPLATES / name).read_bytes())

    def test_incomplete_layout_reports_gaps_and_adds_only_missing_topics(self):
        self.folder.mkdir()
        self.overview.write_bytes(SETTINGS)
        self.handoff.write_bytes(STATE)
        (self.folder / "preferences.md").write_bytes(b"PRIVATE_SAMPLE")
        before = self.snapshot()
        report = self.run_helper(CHECK)
        self.assertIn(b"product-decisions.md", report)
        self.assertNotIn(b"preferences.md", report)
        self.assertEqual(before, self.snapshot())
        self.run_helper(MIGRATE)
        self.assertEqual(len(self.snapshot()), 12)
        self.assertIn(SETTINGS, self.config.read_bytes())
        for path, data in before.items():
            if self.notes / path != self.overview:
                self.assertEqual((self.notes / path).read_bytes(), data)

    def test_overview_migration_keeps_project_details_and_does_not_reset_languages(self):
        self.run_helper(*PRIVATE)
        self.config.unlink()
        intro = b"\xef\xbb\xbf# Project overview\r\n\r\n"
        notes = "<!-- PRIVATE_SAMPLE -->\r\n## Purpose and users\r\nÇalışma alanı".encode()
        self.overview.write_bytes(intro + SETTINGS + notes)
        before = self.snapshot()
        self.assertIn(b"agent-workflow-settings.md", self.run_helper(CHECK))
        self.run_helper("--private", "Other", "Other", success=False)
        self.assertEqual(before, self.snapshot())
        self.run_helper(MIGRATE)
        self.assertIn(SETTINGS, self.config.read_bytes())
        self.assertEqual(intro + notes, self.overview.read_bytes())
        for path, data in before.items():
            if self.notes / path != self.overview:
                self.assertEqual((self.notes / path).read_bytes(), data)
        migrated = self.snapshot()
        self.run_helper(MIGRATE)
        self.assertEqual(migrated, self.snapshot())

    def test_existing_configuration_conflict_preserves_both_sources(self):
        self.run_helper(*PRIVATE)
        self.overview.write_bytes(SETTINGS + b"## Purpose\nPRIVATE_SAMPLE")
        before = self.snapshot()
        self.run_helper(MIGRATE, success=False)
        self.assertEqual(before, self.snapshot())

    def test_ignored_settings_leave_originals_untouched(self):
        (self.notes / ".gitignore").write_text(self.config.name, encoding="utf8")
        self.old_handoff.write_bytes(SETTINGS + STATE)
        before = self.snapshot()
        self.run_helper(MIGRATE, success=False)
        self.assertEqual(before, self.snapshot())

    def test_missing_tracked_topic_requires_recovery_before_repair(self):
        self.run_helper(*PRIVATE)
        topic = self.folder / "known-issues.md"
        topic.write_bytes(b"PRIVATE_SAMPLE")
        subprocess.run(["git", "add", "project-memory"], cwd=self.notes, check=True)
        topic.unlink()
        before = self.snapshot()
        self.run_helper(MIGRATE, success=False)
        self.run_helper(*PRIVATE, success=False)
        self.assertEqual(before, self.snapshot())

    def test_conflicts_never_overwrite_either_layout(self):
        self.decisions.write_bytes(b"PRIVATE_SAMPLE old")
        self.memory.write_bytes(b"PRIVATE_SAMPLE new")
        self.old_handoff.write_bytes(SETTINGS + STATE)
        for conflict in ("two old records", "partial migration"):
            if conflict == "partial migration":
                self.memory.unlink()
                self.folder.mkdir()
                self.handoff.write_bytes(b"existing handoff")
            before = self.snapshot()
            for args in [(CHECK,), (MIGRATE,), PRIVATE]:
                self.run_helper(*args, success=False)
                self.assertEqual(self.snapshot(), before)

    def test_ambiguous_input_preserves_originals(self):
        for content in (SETTINGS + SETTINGS, b"setup = ready\nsetup = pending", b"\xff", b"```ini\n"):
            self.old_handoff.write_bytes(content)
            self.run_helper(MIGRATE, success=False)
            self.assertEqual(self.old_handoff.read_bytes(), content)
            self.assertFalse(self.folder.exists())

    def test_missing_record_does_not_hide_a_pending_deletion(self):
        self.run_helper(MIGRATE, success=False)
        self.decisions.write_bytes(b"PRIVATE_SAMPLE")
        subprocess.run(["git", "add", self.decisions.name], cwd=self.notes, check=True)
        self.decisions.unlink()
        self.run_helper(*PRIVATE, success=False)
        self.assertFalse(self.folder.exists())

    def test_unsafe_destination_or_ignored_memory_stops_before_migration(self):
        self.memory.write_bytes(b"PRIVATE_SAMPLE")
        self.old_handoff.write_bytes(SETTINGS + STATE)
        self.folder.write_bytes(b"collision")
        self.run_helper(MIGRATE, success=False)
        self.folder.unlink()
        (self.notes / ".gitignore").write_text("project-memory/overview.md", encoding="utf8")
        self.run_helper(MIGRATE, success=False)
        self.assertEqual(self.memory.read_bytes(), b"PRIVATE_SAMPLE")
        self.assertFalse(self.folder.exists())

    def test_no_access_outside_a_separate_private_git_root(self):
        self.decisions.write_bytes(b"PRIVATE_SAMPLE")
        (self.notes / ".git").rename(self.notes / "disabled-git")
        self.run_helper(CHECK, success=False)
        self.run_helper(MIGRATE, success=False)
        self.assertEqual(self.decisions.read_bytes(), b"PRIVATE_SAMPLE")
        self.assertFalse(self.folder.exists())
