import unittest

from domain import analyse, EXAMPLE


class MatrixTests(unittest.TestCase):
    def test_translation(self):
        result = analyse(EXAMPLE)
        self.assertEqual(result["translation"], [10, 0, 4])
        self.assertEqual(len(result["review"]), 1)
        self.assertEqual(analyse({"matrix": EXAMPLE["matrix"]})["review"], [])

    def test_singular_and_reflected(self):
        matrix = EXAMPLE["matrix"].copy()
        matrix[4:7] = matrix[:3]
        self.assertTrue(analyse({"matrix": matrix})["singular"])
        matrix[4:7] = [0, -1, 0]
        result = analyse({"matrix": matrix})
        self.assertFalse(result["singular"])
        self.assertIn("reflection", result["review"][0])

    def test_misplaced_translation(self):
        matrix = EXAMPLE["matrix"].copy()
        matrix[3], matrix[12] = matrix[12], 0
        self.assertFalse(analyse({"matrix": matrix})["affine"])
