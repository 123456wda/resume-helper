import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class RepositoryHygieneTests(unittest.TestCase):
    def test_python_bytecode_is_ignored(self):
        ignore_rules = (ROOT / ".gitignore").read_text(encoding="utf-8")

        self.assertIn("__pycache__/", ignore_rules)
        self.assertIn("*.py[cod]", ignore_rules)

    def test_readmes_use_the_derivative_repository_url(self):
        expected_url = "https://github.com/123456wda/resume-helper.git"

        for readme_name in ("README.md", "README_EN.md"):
            readme = (ROOT / readme_name).read_text(encoding="utf-8")
            self.assertIn(expected_url, readme, readme_name)


if __name__ == "__main__":
    unittest.main()
