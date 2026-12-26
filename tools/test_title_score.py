import unittest

from title_score import title_score


class TitleScoreTests(unittest.TestCase):
    def test_empty_title(self):
        result = title_score("")
        self.assertEqual(result["score"], 0)
        self.assertIn("Title is empty", result["issues"])

    def test_readable_title_scores_positive(self):
        result = title_score("How to Build a Free YouTube Workflow in 30 Minutes")
        self.assertGreaterEqual(result["score"], 80)
        self.assertGreater(result["length"], 40)

    def test_hype_is_penalized(self):
        result = title_score("THIS METHOD WILL NEVER FAIL!!!")
        self.assertLess(result["score"], 70)
        self.assertTrue(result["issues"])


if __name__ == "__main__":
    unittest.main()
