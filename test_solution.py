import unittest

from solution import Solution


class TestSolution(unittest.TestCase):
    def test_lengths(self):
        cases = [
            ("(()", 2), (")()())", 4), ("", 0),
            ("(((", 0), (")))", 0), ("(())()", 6),
            ("()(()", 2), (")()(())(", 6),
            ("(" * 15000 + ")" * 15000, 30000),
        ]
        for s, expected in cases:
            with self.subTest(s=s):
                self.assertEqual(Solution().longestValidParentheses(s), expected)


if __name__ == "__main__":
    unittest.main()
