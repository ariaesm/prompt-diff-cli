import unittest

from prompt_diff import diff_prompts, extract_placeholders


class TestPromptDiff(unittest.TestCase):
    def test_extract_placeholders(self):
        text = "Hello {name}, welcome to {{ company }}! Role: {role}"
        self.assertEqual(extract_placeholders(text), {"name", "company", "role"})

    def test_diff_and_drift(self):
        old = "You are helpful.\nAnswer {question} concisely."
        new = "You are a concise expert.\nAnswer {question} for {audience} in Persian."
        report = diff_prompts(old, new)
        self.assertTrue(report["changed"])
        self.assertEqual(report["placeholders_added"], ["audience"])
        self.assertEqual(report["placeholders_removed"], [])
        self.assertGreater(report["token_delta"], 0)
        self.assertIn("-Answer {question} concisely.", report["unified_diff"])


if __name__ == "__main__":
    unittest.main()
