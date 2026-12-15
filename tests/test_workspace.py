import contextlib
import io
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import install


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.parent = Path(tmp.name).resolve()
        self.root = self.parent / "Student workspace"
        self.source = self.parent / "Release"
        for name in ("starter", "kit"):
            shutil.copytree(install.SOURCE / name, self.source / name)
        shutil.copyfile(install.SOURCE / "VERSION", self.source / "VERSION")
        self.run_install()

    def run_install(self, apply=False):
        with contextlib.redirect_stdout(io.StringIO()) as log:
            install.install(self.root, apply, self.source)
        return log.getvalue()

    def desk(self, *args, ok=True):
        result = subprocess.run([sys.executable, str(self.root / "Assistant/desk.py"), *args],
                                encoding="utf-8", capture_output=True, env=self.env())
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout

    @staticmethod
    def env():
        import os
        return dict(os.environ, PYTHONIOENCODING="utf-8")

    def test_clean_install(self):
        self.assertEqual((self.root / "AGENTS.md").read_bytes(), (self.root / "CLAUDE.md").read_bytes())
        for engine in [".agents", ".claude"]:
            self.assertTrue((self.root / engine / "skills/mba/SKILL.md").is_file())
        self.assertEqual(len(list((self.root / "Assistant/skills").glob("*/SKILL.md"))), 9)
        self.assertTrue((self.root / "01-Academics/Reading-Library/Index.md").is_file())
        self.assertIn("No open tasks", self.desk("brief", "2030-10-07"))
        self.assertIn("Files to change: none", self.run_install())

    def test_personal_week(self):
        for name, due in [("ops", "08"), ("overdue", "06"), ("sunday", "13"), ("later", "14")]:
            self.desk("add", name, "2030-10-" + due, "academics", name + " memo", "Read at 09:00", "Student")
        self.desk("add", "ops", "2030-10-08", "academics", "Duplicate", "Check", "Student", ok=False)
        self.desk("add", "../escape", "2030-10-08", "campus", "Test", "Check", "Source", ok=False)
        result = self.desk("brief", "2030-10-07", "--save")
        self.assertIn("Overdue 2030-10-06", result)
        self.assertIn("sunday memo", result)
        self.assertIn("ops memo", result)
        self.assertNotIn("later memo", result)
        self.desk("done", "ops")
        self.assertNotIn("ops memo", self.desk("brief", "2030-10-07"))
        self.desk("brief", "2030-10-07", "--save", ok=False)
        self.assertIn("ops memo", (self.root / "06-Daily-Briefings/2030-10-07.md").read_text(encoding="utf-8"))

    def test_preserve_data_and_preview(self):
        personal = self.root / "00-My-Profile/About-Me.md"
        personal.write_text("Jordan")
        custom = self.root / "My-Skills/personal.md"
        custom.write_text("Private")
        menu = self.root / "Assistant/MENU.md"
        (self.source / "kit/MENU.md").write_text("Next menu")
        self.assertIn("Assistant/MENU.md", self.run_install())
        self.assertNotEqual(menu.read_text(encoding="utf-8"), "Next menu")
        self.run_install(True)
        self.assertEqual(menu.read_text(), "Next menu")
        self.assertEqual(personal.read_text(), "Jordan")
        self.assertEqual(custom.read_text(), "Private")

    def test_conflict_stops_all_changes(self):
        menu = self.root / "Assistant/MENU.md"
        menu.write_text("My changes")
        (self.source / "kit/another.md").write_text("Shared")
        with self.assertRaises(ValueError):
            self.run_install(True)
        self.assertEqual(menu.read_text(), "My changes")
        self.assertFalse((self.root / "Assistant/another.md").exists())

    def test_no_unrelated_directory_or_git(self):
        self.root = self.parent / "other"
        self.root.mkdir()
        (self.root / "existing.md").write_text("private")
        with self.assertRaises(ValueError):
            self.run_install()
        self.root = self.parent / "project" / "workspace"
        (self.root.parent / ".git").mkdir(parents=True)
        with self.assertRaises(ValueError):
            self.run_install()

    def test_failure_restores_files(self):
        menu = self.root / "Assistant/MENU.md"
        prior = menu.read_bytes()
        (self.source / "kit/MENU.md").write_text("Next")
        write = install.atomic

        def interrupt(path, data):
            if path.name == install.STATE:
                raise OSError("Simulated interruption")
            write(path, data)

        with patch.object(install, "atomic", interrupt), self.assertRaises(OSError):
            self.run_install(True)
        self.assertEqual(menu.read_bytes(), prior)

    def test_markdown_links(self):
        import re
        for path in install.SOURCE.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if "://" not in link and not link.startswith("#"):
                    self.assertTrue((path.parent / link.split("#")[0]).exists(), (path, link))


if __name__ == "__main__":
    unittest.main()
