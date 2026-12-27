import io
import re
import unittest
from zipfile import ZipFile

from scripts.check_update import ARTIFACTS, SKILL
from tools.build_release import ROOT, build


class LessonRelease(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        files = build()
        cls.text = files[ARTIFACTS["text"]].decode()
        cls.guide = (ROOT / "references/building-blocks.md").read_text(encoding="utf-8")
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")
        with ZipFile(io.BytesIO(files[ARTIFACTS["zip"]])) as archive:
            cls.skill = archive.read(SKILL + "/SKILL.md").decode()
            cls.bundled = archive.read(SKILL + "/references/building-blocks.md").decode()

    def test_menu_matches_student_instructions(self):
        menu = self.skill.split("## Welcome and choices")[1].split("```markdown\n")[1].split("\n```")[0]
        self.assertEqual(len(re.findall(r"^\*\*\d+\.", menu, re.M)), 2)
        self.assertIn("**1. Learn to explain my code**", menu)
        self.assertIn("**2. Practise an FRQ**", menu)
        self.assertIn(menu, re.sub(r"^> ?", "", self.readme, flags=re.M))
        self.assertIn("type **Hi** and press **Send**", self.readme)
        self.assertIn("**Start AP CSP FRQ Mastery**", self.readme)
        self.assertIn("show the welcome menu", self.text.split("End of reference material.")[1])
        for source in (self.skill, self.text):
            self.assertEqual(source.count(menu), 1)
            self.assertIn("Hi, Hello, Help, Menu", source)
            self.assertIn("only in reply to the menu", source)
            self.assertIn("They never set the answer count", source)

    def test_lesson_handoff_and_navigation(self):
        self.assertEqual(self.bundled, self.guide)
        self.assertIn("[Six building blocks](references/building-blocks.md)", self.skill)
        self.assertNotIn("references/building-blocks.md", self.text)
        self.assertEqual(self.text.count(self.guide), 1)
        for source in (self.skill, self.text):
            lesson = source.split("## One lesson at a time")[1].split("## Version and updates")[0]
            self.assertIn("student's own code", lesson)
            self.assertIn("Wait for the learner", lesson)
            self.assertIn("**Next**", lesson)
            self.assertIn("Never invent a feature", lesson)
            self.assertIn("reset topic progress", lesson)
            self.assertIn("Never automatically restart", lesson)
            steps = source.split("## After a complete practice PPR")[1].split("## Decide what")[0]
            self.assertLess(steps.index("FRQ is already pending"), steps.index("If a lesson is pending"))
            self.assertLess(steps.index("If a lesson is pending"), steps.index("Otherwise, render"))
            self.assertIn("Or say **Learn**", steps)

    def test_six_topics_and_filled_examples(self):
        sections = self.guide.split("\n## ")[1:]
        expected = ["Iteration", "Selection", "Procedures", "Lists", "Abstraction", "Testing and Errors"]
        self.assertEqual([section.splitlines()[0] for section in sections], expected)
        self.assertIn("### Data abstraction", sections[4])
        self.assertIn("### Procedural abstraction", sections[4])
        for name, section in zip(expected, sections):
            self.assertIn("| " + name + " |", self.readme)
            examples = section.split("**Useful phrases** · ")[1:]
            self.assertEqual(len(examples), 2 if name == "Abstraction" else 1)
            for example in examples:
                phrases, rest = example.split("\n\n**Sentence patterns**\n")
                self.assertTrue(2 <= len(phrases.split(" · ")) <= 4)
                patterns, filled = rest.split("\n\n**Your code**\n\n")
                lines = patterns.splitlines()
                self.assertEqual(len(lines), 2)
                for line in lines:
                    self.assertRegex(line, r"^- .*\[[^\]]+\]")
                template = " ".join(line[2:] for line in lines)
                words = re.split(r"\[[^\]]+\]", template)
                answer = filled.splitlines()[0]
                self.assertIsNotNone(re.fullmatch(".+?".join(map(re.escape, words)), answer))
                # Brackets inside Python expressions such as times[i] are real code.
                prose = re.sub(r"`[^`]+`", "", answer)
                self.assertNotRegex(prose, r"\[[a-zA-Z ]+\]")
                if name == "Iteration":
                    self.assertIn(answer, self.readme)
