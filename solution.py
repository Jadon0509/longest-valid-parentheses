import sys


class Solution:
    def longestValidParentheses(self, s: str) -> int:
        """Return the longest contiguous balanced substring's length."""
        stack = [-1]  # Boundary immediately before the first character
        best = 0
        for i, char in enumerate(s):
            if char == "(":
                stack.append(i)
            elif len(stack) == 1:
                stack[0] = i  # An unmatched ')' starts a new boundary
            else:
                stack.pop()
                best = max(best, i - stack[-1])
        return best


if __name__ == "__main__":
    print(Solution().longestValidParentheses(sys.stdin.readline().strip()))
