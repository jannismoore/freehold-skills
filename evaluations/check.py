"""Run with python3 evaluations/check.py in a checkout. Standard library only."""
import re
import subprocess
import sys
import unittest
from pathlib import Path

root = Path(__file__).resolve().parents[1]
skills = root / "skills"


class ReleaseTests(unittest.TestCase):
    def test_self_contained_packages(self):
        for folder in skills.iterdir():
            if not folder.is_dir() or folder.name.startswith("."):
                continue
            with self.subTest(skill=folder.name):
                entry = (folder / "SKILL.md").read_text()
                self.assertEqual(entry.splitlines()[1], "name: " + folder.name)
                self.assertEqual((folder / "LICENSE").read_bytes(), (root / "LICENSE").read_bytes())
                for target in re.findall(r'\]\((.*?)\)', entry):
                    self.assertIn(folder, (folder / target).resolve().parents)
                    self.assertTrue((folder / target).is_file())
                self.assertTrue((root / "examples" / (folder.name + ".md")).is_file())

    def test_payback(self):
        for runs, after, expected in [
            ("12", "5", "Net monthly hours 1.500\nPayback in months 2.000"),
            ("3", "5", "Net monthly hours 0.000\nNo time payback"),
            ("12", "20", "Net monthly hours -1.500\nNo time payback"),
            ("-1", "5", None), ("NaN", "5", None), ("1", "Infinity", None)
        ]:
            with self.subTest(runs=runs, after=after):
                p = subprocess.run([sys.executable, str(skills / "automation-first-step/scripts/payback.py"),
                                    "--monthly-runs", runs, "--old-minutes", "15", "--new-minutes", after,
                                    "--monthly-upkeep-hours", "0.5", "--setup-hours", "3"],
                                   capture_output=True, text=True)
                self.assertEqual(p.returncode, 0 if expected else 2)
                if expected:
                    self.assertEqual(p.stdout.strip(), expected)


if __name__ == "__main__":
    unittest.main()
