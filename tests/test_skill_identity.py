import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class SkillIdentityTests(unittest.TestCase):
    def test_runtime_identity_is_resume_helper(self):
        skill_md = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        installer = (ROOT / "install.sh").read_text(encoding="utf-8")
        prompt_builder = (ROOT / "scripts" / "build_prompt.py").read_text(encoding="utf-8")
        input_checker = (ROOT / "scripts" / "check_inputs.py").read_text(encoding="utf-8")

        self.assertIn("name: resume-helper", skill_md)
        self.assertIn("activation: /resume-helper", skill_md)
        self.assertIn('SKILL_NAME="resume-helper"', installer)
        self.assertIn("`resume-helper`", prompt_builder)
        self.assertIn("resume-helper input check", input_checker)


if __name__ == "__main__":
    unittest.main()
