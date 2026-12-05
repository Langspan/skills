"""Reject metadata that would hide or misroute an installed skill."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate import agent_metadata


class SkillMetadataTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "openai.yaml"
        self.fields = {
            "display_name": "Example Skill",
            "short_description": "Complete a bounded engineering task",
            "default_prompt": "Use $example-skill to resolve this task.",
        }

    def write(self):
        self.path.write_text("interface:\n" + "".join(
            f"  {key}: {json.dumps(value)}\n" for key, value in self.fields.items()
        ))

    def test_complete_metadata_selects_the_exact_skill(self):
        self.write()
        self.assertEqual(agent_metadata(self.path, "example-skill"), self.fields)

    def test_missing_prompt_is_rejected(self):
        del self.fields["default_prompt"]
        self.write()
        with self.assertRaisesRegex(ValueError, "Missing"):
            agent_metadata(self.path, "example-skill")

    def test_another_skill_or_prefix_is_rejected(self):
        for selector in ("$other-skill", "$example-skill-extra"):
            with self.subTest(selector=selector):
                self.fields["default_prompt"] = f"Use {selector} for this task."
                self.write()
                with self.assertRaisesRegex(ValueError, "exact skill"):
                    agent_metadata(self.path, "example-skill")

    def test_duplicate_and_non_string_fields_are_rejected(self):
        self.write()
        self.path.write_text(self.path.read_text() + '  display_name: "Other"\n')
        with self.assertRaisesRegex(ValueError, "unique"):
            agent_metadata(self.path, "example-skill")
        self.fields["display_name"] = False
        self.write()
        with self.assertRaisesRegex(ValueError, "non-string"):
            agent_metadata(self.path, "example-skill")

    def test_invalid_short_description_is_rejected(self):
        for text in ("", "brief", "a" * 65):
            with self.subTest(text=text):
                self.fields["short_description"] = text
                self.write()
                with self.assertRaises(ValueError):
                    agent_metadata(self.path, "example-skill")


if __name__ == "__main__":
    unittest.main()
