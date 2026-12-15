import unittest

from code_review_bench.benchmark import CodeReviewCase, baseline_review, score_reviewer


class TestCodeReviewBenchmark(unittest.TestCase):
    def test_baseline_reviewer_achieves_perfect_f1_on_core_fixtures(self):
        # Intentionally defective educational fixtures (isolated test data only)
        cases = [
            CodeReviewCase("c1", "python", 'q = f"SELECT * FROM users WHERE id = {uid}"', ("sql_injection",)),
            CodeReviewCase("c2", "python", "result = eval(user_input)", ("code_injection",)),
            CodeReviewCase("c3", "python", "try:\n  run()\nexcept:\n  pass", ("silent_exception",)),
            CodeReviewCase("c4", "python", "subprocess.run(cmd, shell=True)", ("command_injection",)),
        ]
        preds = {c.case_id: baseline_review(c.snippet) for c in cases}
        metrics = score_reviewer(cases, preds)
        self.assertEqual(metrics["precision"], 1.0)
        self.assertEqual(metrics["recall"], 1.0)
        self.assertEqual(metrics["f1"], 1.0)

    def test_false_positive_reduces_precision(self):
        cases = [CodeReviewCase("c1", "python", "print('safe')", ())]
        metrics = score_reviewer(cases, {"c1": {"sql_injection"}})
        self.assertEqual(metrics["precision"], 0.0)
        self.assertEqual(metrics["false_positives"], 1)


if __name__ == "__main__":
    unittest.main()
