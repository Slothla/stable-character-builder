#!/usr/bin/env python3
"""Tests for build_st_v2.py. Run: python scripts/test_build_st_v2.py"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_st_v2 as b  # noqa: E402


def make_dir(tmp, files):
    for name, text in files.items():
        (Path(tmp) / name).write_text(text, encoding="utf-8")
    return tmp


BASIC = {
    "Test_01_APD_v1.txt": "APD text",
    "Test_02_ED_v1.txt": "ED text",
    "Test_03_Scenario_v1.txt": "Scenario text",
    "Test_04_Intro_v1.txt": "Intro text",
    "Test_05_Greeting_v1.txt": "Hello {{user}}.",
    "Test_05_Greeting_v1_EN.txt": "English variant",
    "Test_06_Notes_v1.txt": "notes must never be included",
}


class BuildTest(unittest.TestCase):
    def run_build(self, files, extra=()):
        with tempfile.TemporaryDirectory() as tmp:
            make_dir(tmp, files)
            out = Path(tmp) / "card.json"
            code = b.main(["--dir", tmp, "--name", "Test", "--out", str(out), *extra])
            card = json.loads(out.read_text(encoding="utf-8")) if out.exists() else None
            return code, card

    def test_mapping(self):
        code, card = self.run_build(BASIC)
        self.assertEqual(code, 0)
        d = card["data"]
        self.assertEqual(card["spec"], "chara_card_v2")
        self.assertEqual(card["spec_version"], "2.0")
        self.assertEqual(d["description"], "APD text")
        self.assertEqual(d["system_prompt"], "{{original}}\n\nED text")
        self.assertEqual(d["scenario"], "Scenario text")
        self.assertEqual(d["first_mes"], "Hello {{user}}.")
        self.assertEqual(d["creator_notes"], "Intro text")
        self.assertEqual(d["personality"], "")
        for k in b.REQUIRED_DATA:
            self.assertIn(k, d)
        self.assertNotIn("notes must never", json.dumps(card, ensure_ascii=False))
        self.assertEqual(card["first_mes"], d["first_mes"])  # V1 mirror

    def test_no_original_and_fallback(self):
        _, card = self.run_build(BASIC, ["--no-original"])
        self.assertEqual(card["data"]["system_prompt"], "ED text")
        _, card = self.run_build(BASIC, ["--ed-in-description"])
        self.assertEqual(card["data"]["system_prompt"], "")
        self.assertTrue(card["data"]["description"].endswith("ED text"))

    def test_missing_ed_fails(self):
        files = dict(BASIC)
        del files["Test_02_ED_v1.txt"]
        code, card = self.run_build(files)
        self.assertEqual(code, 1)
        self.assertIsNone(card)

    def test_lint_comment_block(self):
        fields = {"first_mes": "hi\n<!-- [State: X]\nA: 1\n-->", "scenario": "s", "creator_notes": "i"}
        warnings = b.lint(fields)
        self.assertTrue(any("details" in w for w in warnings))

    def test_lint_od_macro(self):
        warnings = b.lint({"system_prompt": "{{random::a::b}} {{user}}", "scenario": "s", "creator_notes": "i"})
        self.assertTrue(any("random" in w for w in warnings))
        self.assertFalse(any("{{user}}" in w for w in warnings))


if __name__ == "__main__":
    unittest.main()
