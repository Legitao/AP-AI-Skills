import hashlib
import io
import json
from pathlib import Path
import re
import tempfile
import unittest
from urllib.error import HTTPError
from unittest.mock import MagicMock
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

    @patch("time.sleep")
    @patch("urllib.request.build_opener")
    def test_transient_error_retry(self, opener, sleep):
        response = MagicMock()
        response.__enter__.return_value.status = 200
        response.__enter__.return_value.read.return_value = self.files["version.json"]
        def error(code, wait="0"):
            return HTTPError(updater.BASE, code, "error", {"Retry-After": wait}, None)

        request = opener.return_value.open
        request.side_effect = [error(503), response]
        self.assertEqual(updater.check(self.version)["status"], "current")
        sleep.assert_called_once_with(1)
        for errors in ([error(403)], [error(503, "60")], [error(503) for _ in range(3)]):
            request.reset_mock()
            request.side_effect = errors
            self.assertEqual(updater.check(self.version)["status"], "unavailable")
            self.assertEqual(request.call_count, len(errors))

    def test_ppr_handoff(self):
        ready = "✅ **Your practice PPR is ready!**"
        invitation = "Send me one FRQ at a time."
        with ZipFile(io.BytesIO(self.files[updater.ARTIFACTS["zip"]])) as z:
            installed = z.read(updater.SKILL + "/SKILL.md").decode()
        for text in (installed, self.files[updater.ARTIFACTS["text"]].decode()):
            self.assertEqual(text.count(ready), 1)
            ppr, steps = text.split("## After a complete practice PPR")
            self.assertEqual(ppr.split("## Fixed practice format")[1].count("```python"), 4)
            self.assertNotIn(ready, ppr)
            self.assertIn("Never show the ready message for an incomplete PPR", steps)
            self.assertIn("If an FRQ is already pending, skip the ready message", steps)
            self.assertLess(steps.index("**Comments removed.**"), steps.index(ready))
            self.assertIn("---\n\n" + ready + "\n\n" + invitation, steps)
            self.assertNotIn("output the PPR only when complete, then stop", text)
        for name in ("README.md", "examples.md"):
            demo = (ROOT / name).read_text().split("## Personalized Project Reference")[1]
            self.assertEqual(demo.split(ready)[0].count("```python"), 4)
            self.assertIn(ready + "\n\n" + invitation, demo)

    def test_template_guidance_in_both_formats(self):
        with ZipFile(io.BytesIO(self.files[updater.ARTIFACTS["zip"]])) as z:
            skill = z.read(updater.SKILL + "/SKILL.md").decode()
        text = self.files[updater.ARTIFACTS["text"]].decode()

        def guide(source):
            return source.split("## Template simplicity and memorability\n")[1].split("## Answer count")[0]

        section = guide(skill)
        self.assertEqual(section, guide(text))
        self.assertIn("Use these comparisons silently", section)
        comparisons = section.split("\n### ")[1:]
        self.assertGreaterEqual(len(comparisons), 4)
        for example in comparisons:
            self.assertIn("**Weaker ", example)
            self.assertIn("**Why**", example)
            template = example.split("**Better template** · ")[1].splitlines()[0]
            answer = example.split("**Filled answer** · ")[1].splitlines()[0]
            words = re.split(r'\[[^\]]+\]', template)
            self.assertGreater(len(words), 1)
            self.assertIsNotNone(re.fullmatch('.+?'.join(map(re.escape, words)), answer))
            self.assertNotRegex(answer, r'\[[a-zA-Z ]+\]')
        self.assertIn("count stays unchanged", comparisons[1])
        self.assertIn("4 is less than 6", comparisons[2])

    def test_phrase_bank(self):
        bank = (ROOT / "references/phrase-bank.md").read_text(encoding="utf-8")
        sections = bank.split("\n## ")[1:]
        self.assertEqual([section.splitlines()[0] for section in sections], [
            "1 · Program Design, Function, and Purpose",
            "2(a) · Algorithm Development",
            "2(b) · Errors and Testing",
            "2(c) · Data and Procedural Abstraction",
        ])
        for section in sections:
            rows = section.split("| Avoid | Prefer |\n| --- | --- |\n")[1].strip().splitlines()
            self.assertGreaterEqual(len(rows), 12)
            self.assertEqual(len(rows), len(set(rows)))
            for row in rows:
                left, avoid, prefer, right = row.split("|")
                self.assertEqual(left + right, "")
                self.assertTrue(avoid.strip() and prefer.strip())
                self.assertNotEqual(avoid.strip(), prefer.strip())
            self.assertIn("[", rows[0].split("|")[2])
        self.assertIn("The loop processes one item at a time.", sections[1])
        self.assertIn("buys each affordable item and records its price", sections[0])

        text = self.files[updater.ARTIFACTS["text"]].decode()
        with ZipFile(io.BytesIO(self.files[updater.ARTIFACTS["zip"]])) as archive:
            core = archive.read(updater.SKILL + "/SKILL.md").decode()
            self.assertEqual(archive.read(updater.SKILL + "/references/phrase-bank.md").decode(), bank)
        self.assertIn("[Phrase Bank](references/phrase-bank.md)", core)
        self.assertIn("[Phrase Bank](references/phrase-bank.md)", (ROOT / "README.md").read_text())
        self.assertEqual(text.count(bank), 1)
        self.assertNotIn("references/phrase-bank.md", text)
        for source in (core, text):
            guide = source.split("## Use the Phrase Bank")[1].split("## Template simplicity")[0]
            self.assertIn("silently consult", guide)
            self.assertIn("## Review an AI response", guide)
            self.assertIn("**Avoid → Prefer**", guide)
            self.assertIn("Propose changes only", guide)
