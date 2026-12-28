import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates"
EXPECTED = {
    "speech-cleanup": {"natural-clean"},
    "captions": {"clean-white", "white-outline"},
    "b-roll": {"full-frame"},
    "motion-graphics": {"minimal-title", "minimal-callout", "subtle-zoom", "soft-fade"},
    "transitions": {"clean-cut", "fade-to-black"},
    "audio-and-color": {"natural-voice", "neutral-color"},
    "export": {"vertical-1080p"},
}


def load(name):
    return json.loads((TEMPLATES / f"{name}.json").read_text())


class PresetTemplateTests(unittest.TestCase):
    def test_catalogs_are_versioned_and_have_expected_ids(self):
        for name, ids in EXPECTED.items():
            with self.subTest(name=name):
                catalog = load(name)
                self.assertEqual(catalog["schema_version"], "1.0")
                self.assertEqual(set(catalog["presets"]), ids)
                skill = (ROOT / ".agents" / "skills" / name / "SKILL.md").read_text()
                for preset in ids:
                    self.assertIn(preset, skill)

    def test_skill_examples_resolve_against_fixture(self):
        fixture = json.loads((ROOT / "tests" / "preset-example-fixture.json").read_text())
        for name, ids in EXPECTED.items():
            skill = (ROOT / ".agents" / "skills" / name / "SKILL.md").read_text()
            example = skill.split("## Example\n", 1)[1].split("## QC", 1)[0]
            proposals = json.loads(re.search(r"`(\[.*?\])`", example).group(1))
            for proposal in proposals:
                self.assertLessEqual(set(proposal), {"action", "evidence_id", "preset", "asset_id"})
                self.assertIn(proposal["evidence_id"], fixture["evidence_ids"])
                self.assertIn(proposal["preset"], ids)
                if "asset_id" in proposal:
                    self.assertIn(proposal["asset_id"], fixture["asset_ids"])

    def test_caption_styles_are_white_and_default_outlined(self):
        brand = load("personal-branding")
        captions = load("captions")["presets"]
        self.assertEqual(brand["schema_version"], "1.0")
        self.assertEqual(brand["defaults"]["language"], "en")
        self.assertEqual(brand["defaults"]["default_caption_preset"], "white-outline")
        for preset in captions.values():
            self.assertEqual(preset["text_color"], "#FFFFFF")
            self.assertNotIn("highlight_color", preset)
        self.assertEqual(captions["clean-white"]["outline_width_px"], 0)
        self.assertGreater(captions["white-outline"]["outline_width_px"], 0)
        self.assertEqual(captions["white-outline"]["outline_color"], "#000000")

    def test_bounded_effects_and_export_profile(self):
        zoom = load("motion-graphics")["presets"]["subtle-zoom"]
        self.assertLessEqual(zoom["scale_min"], zoom["scale"])
        self.assertLessEqual(zoom["scale"], zoom["scale_max"])
        fade = load("transitions")["presets"]["fade-to-black"]
        self.assertLessEqual(fade["duration_ms"], fade["duration_max_ms"])
        self.assertTrue(fade["preserve_duration"])
        export = load("export")["presets"]["vertical-1080p"]
        self.assertEqual((export["width"], export["height"], export["container"]), (1080, 1920, "mp4"))


if __name__ == "__main__":
    unittest.main()
