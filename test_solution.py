import unittest
from itertools import product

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

    def test_exhaustive_short_inputs(self):
        # Independent oracle: extend every start until its balance goes negative.
        def reference(s):
            best = 0
            for left in range(len(s)):
                depth = 0
                for right in range(left, len(s)):
                    depth += 1 if s[right] == "(" else -1
                    if depth < 0:
                        break
                    if depth == 0:
                        best = max(best, right - left + 1)
            return best

        solve = Solution().longestValidParentheses
        for n in range(11):
            for chars in product("()", repeat=n):
                s = "".join(chars)
                self.assertEqual(solve(s), reference(s), s)


if __name__ == "__main__":
    unittest.main()
