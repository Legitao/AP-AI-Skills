import hashlib
import io
import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from scripts import check_update as updater
from tools.build_release import ROOT, build


class Updates(unittest.TestCase):
    def setUp(self):
        self.files = build()
        self.manifest = json.loads(self.files["version.json"])
        self.version = self.manifest["version"]

    def test_published_files(self):
        for name, content in self.files.items():
            self.assertEqual((ROOT / name).read_bytes(), content, name)
        for path, digest in self.manifest["sha256"].items():
            self.assertEqual(hashlib.sha256(self.files[path]).hexdigest(), digest)

    def test_installed_and_standalone(self):
        txt = self.files[updater.ARTIFACTS["text"]].decode()
        self.assertNotIn("scripts/check_update.py", txt)
        with ZipFile(io.BytesIO(self.files[updater.ARTIFACTS["zip"]])) as z:
            self.assertIsNone(z.testzip())
            for path in ("SKILL.md", "scripts/check_update.py"):
                self.assertEqual(z.read(updater.SKILL + "/" + path), (ROOT / path).read_bytes())
            refs = sorted((ROOT / "references").glob("*.md"))
            for path in refs:
                self.assertIn(path.read_text(), txt)
                self.assertEqual(z.read(updater.SKILL + "/references/" + path.name), path.read_bytes())
            skill = z.read(updater.SKILL + "/SKILL.md").decode()
            for src in (txt, skill):
                for marker in ("**Update skill**", "**Skill version**", "version.json",
                               "exactly 3 complete answers", "## Personalized Project Reference"):
                    self.assertIn(marker, src)
        pairs = re.findall(r'\*\*Template\*\*\n\n(.+)\n\n\*\*Answer\*\*\n\n(.+)', txt)
        self.assertEqual(len(pairs), 67)
        for template, answer in pairs:
            words = re.split(r'\[[^\]]+\]', template)
            self.assertIsNotNone(re.fullmatch('.+?'.join(map(re.escape, words)), answer))

    def test_numeric_order(self):
        self.assertGreater(updater.numbers("1.10.0"), updater.numbers("1.9.9"))
        self.assertLess(updater.numbers("1.9.9"), updater.numbers("2.0.0"))
        for invalid in ("", "1.0", "1.0.0-rc", "01.0.0", None, 1):
            with self.assertRaises(ValueError):
                updater.numbers(invalid)

    def test_current_and_older_releases_only_check_version(self):
        for v, status in [(self.version, "current"), ("9999.0.0", "ahead")]:
            with patch.object(updater, "download", side_effect=self.files.__getitem__) as get:
                self.assertEqual(updater.check(v, "text")["status"], status)
                get.assert_called_once_with("version.json")

    def test_verified_update(self):
        for mode, name in updater.ARTIFACTS.items():
            with tempfile.TemporaryDirectory() as dest, patch.object(
                    updater.tempfile, "mkdtemp", return_value=dest), patch.object(
                    updater, "download", side_effect=self.files.__getitem__) as get:
                result = updater.check("0.9.9", mode)
                self.assertEqual(result["status"], "staged")
                self.assertEqual(result["latest"], self.version)
                self.assertEqual(Path(result["path"]).read_bytes(), self.files[name])
                self.assertEqual([call.args for call in get.call_args_list], [("version.json",), (name,)])

    def test_offline_and_invalid(self):
        for value in (TimeoutError(), b'not json', b'{}', b'[]', {**self.manifest, "skill": "another"},
                      {**self.manifest, "schema": 2}, {**self.manifest, "version": "1..0"}):
            if isinstance(value, dict):
                value = json.dumps(value).encode()
            with patch.object(updater, "download", side_effect=[value]):
                self.assertEqual(updater.check("0.9.9", "text"), {"status":"unavailable", "active":"0.9.9"})

    def test_partial_or_corrupt_download(self):
        for mode in ("text", "zip"):
            for data in (OSError(), b"partial response", self.files[updater.ARTIFACTS[mode]][:-50]):
                with patch.object(updater, "download", side_effect=[self.files["version.json"], data]):
                    r = updater.check("0.9.9", mode)
                    self.assertEqual(r["status"], "available")
                    self.assertNotIn("path", r)
        bad = json.dumps({**self.manifest, "version": "9999.0.0"}).encode()
        for mode, name in updater.ARTIFACTS.items():
            with patch.object(updater, "download", side_effect=[bad, self.files[name]]):
                self.assertEqual(updater.check(self.version, mode)["status"], "available")

    def test_public_requests_only(self):
        with patch("urllib.request.build_opener") as opener:
            response = opener.return_value.open.return_value.__enter__.return_value
            response.status = 200
            response.read.return_value = self.files["version.json"]
            updater.check(self.version)
            req = opener.return_value.open.call_args.args[0]
            self.assertEqual(req.full_url, updater.BASE + "version.json")
            self.assertEqual(req.get_method(), "GET")
            self.assertIsNone(req.data)
            self.assertFalse(req.has_header("Authorization"))
            with self.assertRaises(ValueError):
                updater.download("untrusted-file")
            self.assertEqual(opener.call_count, 1)
