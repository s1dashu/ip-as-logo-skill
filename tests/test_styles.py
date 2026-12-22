"""Regression checks for the two generation paths and their README examples."""

import re
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / "SKILL.md").read_text(encoding="utf-8")
README = (ROOT / "README.md").read_text(encoding="utf-8")


class StyleTests(unittest.TestCase):
    def test_style_boundaries(self):
        shared, rest = SKILL.split("## Style 1 · Mascot\n")
        mascot, rest = rest.split("## Style 2 · App Icon\n")
        icon, delivery = rest.split("## Delivery behavior\n")
        self.assertIn("both styles", shared)
        self.assertIn("lower-left", mascot)
        self.assertIn("exactly three semantic colors", mascot)
        self.assertNotIn("exactly three semantic colors", shared + icon + delivery)
        self.assertNotIn("Never tell the image generator", shared + icon + delivery)

        (prompt,) = re.findall(r"```text\n(.*?)\n```", icon, re.DOTALL)
        self.assertEqual(
            set(re.findall(r"<(.*?)>", prompt)),
            {
                "product",
                "background color",
                "subject description",
            },
        )
        for phrase in ("app icon", "1:1", "32px", "soft directional illumination"):
            self.assertIn(phrase, prompt)
        for phrase in ("lower-left", "muted", "saturation", "refined color palette"):
            self.assertNotIn(phrase, prompt)

    def test_showcases(self):
        covers = re.findall(r"!\[.*?\]\((assets/.*?\.webp)\)", README)
        self.assertEqual(len(covers), 2)
        self.assertEqual(len(set(covers)), 2)
        for style, path in zip(("Mascot", "App Icon"), covers, strict=True):
            self.assertIn(f"[{style} showcase]({path})", SKILL)
            with Image.open(ROOT / path) as image:
                image.load()
                self.assertEqual(image.format, "WEBP")
                self.assertEqual(image.size, (2560, 2200))
