
import unittest
from pathlib import Path

class TestWebsite(unittest.TestCase):

    def setUp(self):
        self.html_file = Path("src/index.html")
        self.assertTrue(
            self.html_file.exists(),
            "Website HTML file is missing"
        )
        self.content = self.html_file.read_text(
            encoding="utf-8"
        )

    def test_page_title(self):
        self.assertIn(
            "<title>DevOps CI/CD Lab</title>",
            self.content
        )

    def test_heading(self):
        self.assertIn(
            "Welcome to DevOps CI/CD Lab!",
            self.content
        )

    def test_pipeline_message(self):
        self.assertIn(
            "GitHub Actions",
            self.content
        )

if __name__ == "__main__":
    unittest.main()
