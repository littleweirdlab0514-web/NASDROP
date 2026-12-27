"""Use local Git only. Never create a real release or publish an image."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".github/scripts/sync_stable.py"


class StableSyncTests(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, encoding="utf-8").strip()

    def run_sync(self, version, success=True):
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), version],
                                cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stderr

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Local Test")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        self.git("config", "core.autocrlf", "input")
        self.guides = [ROOT / "docs" / f"{guide}{suffix}.md"
                       for guide in ("AI_INSTALL", "DOCKER_INSTALL")
                       for suffix in ("", ".ko")]
        for p in self.guides + [ROOT / f for f in [
                "README.md", "docs/README.ko.md", "docs/DEVELOPMENT.md",
                "docker/compose.release.yaml", "compose.yaml",
                "docs/COMPONENT_COMPATIBILITY.md", "synology/package/INFO"]]:
            target = self.root / p.relative_to(ROOT)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, target)
        self.git("add", ".")
        self.git("commit", "-qm", "base")
        self.git("switch", "-qc", "candidate")
        (self.root / "synology/package/INFO").write_text('version="99.1.0-10"\n')
        (self.root / "Dockerfile").write_text("ARG NASDROP_VERSION=99.1.0\n")
        (self.root / "backend.py").write_text(
            'PACKAGE_VERSION = setting("NAS_PORTAL_VERSION", "99.1.0")\n')
        self.git("add", ".")
        self.git("commit", "-qm", "candidate")
        self.git("tag", "-a", "v99.1.0-10", "-m", "stable")
        self.git("switch", "-q", "main")
        (self.root / "keep.txt").write_text("main-only work")
        self.git("add", ".")
        self.git("commit", "-qm", "main change")

    def test_merge_and_repeat(self):
        self.run_sync("99.1.0-10")
        head = self.git("rev-parse", "HEAD")
        self.git("merge-base", "--is-ancestor", "v99.1.0-10", "HEAD")
        self.assertEqual(self.git("show", "HEAD:keep.txt"), "main-only work")
        self.assertIn('NASDROP_VERSION: "99.1.0"', self.git("show", "HEAD:compose.yaml"))
        spk = "nasdrop-99.1.0-10-x86_64.spk"
        for path in ("README.md", "docs/README.ko.md"):
            text = self.git("show", "HEAD:" + path)
            self.assertIn(f"[{spk}]", text)
            self.assertIn(f"/releases/download/v99.1.0-10/{spk})", text)
            before = self.git("show", "HEAD^:" + path)
            self.assertEqual([s for s in before.splitlines() if ".zip" in s],
                             [s for s in text.splitlines() if ".zip" in s])
        self.assertIn("synology/dist/" + spk, self.git("show", "HEAD:docs/DEVELOPMENT.md"))
        for p in self.guides + [ROOT / "docker/compose.release.yaml"]:
            text = self.git("show", "HEAD:" + p.relative_to(ROOT).as_posix())
            self.assertIn("nasdrop:99.1.0-10", text)
        self.run_sync("99.1.0-10")
        self.assertEqual(head, self.git("rev-parse", "HEAD"))
        self.assertFalse(self.git("status", "--porcelain"))

    def test_reject_downgrade_and_inconsistent_tag(self):
        self.run_sync("99.1.0-10")
        head = self.git("rev-parse", "HEAD")
        self.git("tag", "v99.1.0-11")
        self.assertIn("Tag/INFO", self.run_sync("99.1.0-11", False))
        self.git("switch", "-qc", "older")
        (self.root / "synology/package/INFO").write_text('version="99.1.0-9"\n')
        self.git("commit", "-qam", "older")
        self.git("tag", "v99.1.0-9")
        self.git("switch", "-q", "main")
        self.assertIn("downgrade", self.run_sync("99.1.0-9", False))
        self.assertEqual(head, self.git("rev-parse", "HEAD"))

    def check_missing_link(self, path):
        page = self.root / path
        page.write_text(page.read_text(encoding="utf-8").replace("[nasdrop-", "[package-"),
                        encoding="utf-8")
        self.git("commit", "-qam", "remove expected link")
        head = self.git("rev-parse", "HEAD")
        error = self.run_sync("99.1.0-10", False)
        self.assertIn("Expected one", error)
        self.assertIn(path, error)
        self.assertEqual(head, self.git("rev-parse", "HEAD"))

    def test_missing_english_link_stops_sync(self):
        self.check_missing_link("README.md")

    def test_missing_korean_link_stops_sync(self):
        self.check_missing_link("docs/README.ko.md")

    def test_conflicting_main_not_overwritten(self):
        (self.root / "backend.py").write_text("local changes\n")
        self.git("add", ".")
        self.git("commit", "-qm", "conflict")
        head = self.git("rev-parse", "HEAD")
        self.run_sync("99.1.0-10", False)
        self.assertEqual(head, self.git("rev-parse", "HEAD"))
