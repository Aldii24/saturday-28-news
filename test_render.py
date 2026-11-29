"""Drive the shipped page drawer and the entrypoint that copies its PNG."""

import hashlib
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PNG = ROOT / "entry.png"

REQUIRED = (
    "Holodomor",
    "Algeria",
    "Hicks Bay",
    "George Russell",
    "Sarawak",
    "26-8",
    "Malinin",
    "53.7%",
    "1,246",
    "Saturday 28 November 2026",
    "Pacific Archer",
)


class PageTests(unittest.TestCase):
    def test_drawer_is_deterministic_and_names_the_confirmed_day(self):
        first = self.render()
        second = self.render()
        self.assertEqual(first, second)
        self.assertLessEqual(len(second), 1048576)
        self.assertNotIn("CLIPPED", first)
        for fact in REQUIRED:
            self.assertIn(fact, first)
        stories = [
            line for line in first.splitlines()
            if line.startswith("ALSO ") or line.startswith("CARD ") or line.startswith("STAT ") or line.startswith("LEAD ")
        ]
        self.assertEqual(sum(line.startswith("ALSO ") for line in stories), 27)
        self.assertEqual(sum(line.startswith("CARD ") for line in stories), 12)
        self.assertEqual(sum(line.startswith("STAT ") for line in stories), 6)
        self.assertEqual(sum(line.startswith("LEAD ") for line in stories), 4)
        self.assertIn("VOTE Chiang 53.7% Shen 45.7%", first)
        self.assertIn("Siguatepeque", first)
        self.assertIn("305.31", first)
        self.assertIn("Myanmar: wedding strike", first)
        self.assertIn("Netanyahu offers Eisenkot", first)
        self.assertFalse(any("Pacific Archer" in line for line in stories))
        self.assertIn("CHECK", first)
        self.assertIn("Thu 26", first)
        self.assertNotIn("100th", first)

        from PIL import Image

        image = Image.open(PNG)
        self.assertEqual(image.size, (1024, 1024))
        self.assertEqual(image.format, "PNG")

    def test_entrypoint_copies_the_same_png(self):
        self.render()
        expected = PNG.read_bytes()
        subprocess.run(["node", "main.ts"], cwd=ROOT, check=True)
        copied = Path(r"C:\output\entry.png").read_bytes()
        self.assertEqual(hashlib.sha256(copied).hexdigest(), hashlib.sha256(expected).hexdigest())

    def render(self):
        run = subprocess.run(
            ["python", "render.py"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(run.stderr, "")
        return run.stdout


if __name__ == "__main__":
    unittest.main()
