"""Run from the Backend folder: python -m unittest"""
import re
import runpy
import unittest
from pathlib import Path

BUILD = Path(__file__).resolve().parent.parent / "data" / "build_offline.py"


class OfflineData(unittest.TestCase):
    def setUp(self):
        self.script = runpy.run_path(str(BUILD))

    def test_file_is_up_to_date(self):
        saved = self.script["OUTPUT"].read_text(encoding="utf-8")
        self.assertEqual(saved, self.script["build"](), "Run python data/build_offline.py")

    def test_every_keyword_belongs_to_the_graph(self):
        labels, _ = self.script["read_graph"]()
        for concept, pattern in self.script["KEYWORDS"].items():
            self.assertIn(labels[concept], ("Emotion", "Symptom"))
            re.compile(pattern)


if __name__ == "__main__":
    unittest.main()
