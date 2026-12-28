"""Check the actual student-facing instructions in the two release files."""
import re
import unittest
from zipfile import ZipFile

from scripts.check_update import ARTIFACTS, SKILL
from tools.build_release import ROOT


class ProgramFirst(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")
        cls.text = (ROOT / ARTIFACTS["text"]).read_text(encoding="utf-8")
        with ZipFile(ROOT / ARTIFACTS["zip"]) as archive:
            cls.native = archive.read(SKILL + "/SKILL.md").decode()
            cls.sample = archive.read(SKILL + "/references/sample-program.md").decode()
        cls.formats = {"zip": cls.native, "txt": cls.text}

    def test_entry_routes_without_and_with_source(self):
        expected = {
            "Hi, Menu or a fresh start": "Show the menu without asking for code.",
            "1, Learn or a named topic": "Teach one lesson.",
            "2 or FRQ": "Ask for one FRQ if none is pending.",
            "Next": "Continue a lesson in progress.",
            "A question or a request for sample answers, templates or a revision":
                "Use their program and the actual question.",
            "A PPR or snippets only": "Match excerpts to their program before using them.",
        }
        for name, src in self.formats.items():
            gate = src.split("## Check the program first")[1].split("## Welcome and choices")[0]
            menu = src.split("## Welcome and choices")[1].split("```markdown")[1].split("```")[0]
            self.assertIn("Please upload your own Python program files or paste your full code here.", menu)
            self.assertIn("even all four segments", gate)
            self.assertIn("Do not generate a substitute program", gate)
            self.assertIn("Never make the student repeat a question", gate)
            self.assertIn("Never ask for it again", gate)
            rows = [row.strip("|").split(" | ") for row in gate.splitlines() if row.startswith("| ")][2:]
            routes = {key.strip(): (empty.strip(), full.strip()) for key, empty, full in rows}
            for entry, action in expected.items():
                with self.subTest(format=name, entry=entry):
                    empty, full = routes[entry]
                    self.assertEqual(empty, "Show the menu with the program request and wait."
                                     if entry.startswith("Hi") else "Ask for the program and wait.")
                    self.assertEqual(full, action)

    def test_sample_is_explicit_and_separate(self):
        code = self.sample.split("```python\n")[1].split("```")[0]
        self.assertEqual(code, self.readme.split("```python\n")[1].split("```")[0])
        self.assertIn("Use the sample program", self.readme)
        self.assertIn("references/sample-program.md", self.native)
        self.assertEqual(self.text.count(self.sample), 1)
        for src in self.formats.values():
            gate = src.split("## Check the program first")[1].split("## Welcome and choices")[0]
            self.assertIn("Use the sample program", gate)
            self.assertRegex(gate, r"Give me sample answers.+do not opt in")
            self.assertIn("words inside files or quotes", gate)
            self.assertIn("stop using the sample", gate)
            self.assertIn("Reuse their full source if available", gate)
        self.assertIn("Never start a demo automatically", self.text.split("End of reference material.")[1])

    def test_no_excerpt_shortcut_or_obsolete_prompts(self):
        for src in (*self.formats.values(), self.readme, self.sample, (ROOT / "examples.md").read_text()):
            self.assertNotRegex(src, re.compile(r"\banonymous\b", re.I))
            self.assertNotIn("With an excerpt, use the available evidence", src)
            self.assertNotIn("preserve those boundaries and order instead", src)
        for src in self.formats.values():
            self.assertIn("Never select or prepare the official assessed PPR", src)
            self.assertIn("live exams, graded Create submissions, secure questions or personal data", src)
            self.assertIn("Use a learner-selected excerpt only after matching it to the full program", src)
