# Longest valid parentheses

Find the length of the longest contiguous, well-formed substring in a string of up to 30,000 parentheses.

Run with Python 3 and no external dependencies.

```sh
echo ')()())' | python3 solution.py
# 4
python3 -m unittest -v
```

The stack holds a boundary index followed by the positions of unmatched opening parentheses. Initially the boundary is -1. An unmatched closing parenthesis moves the boundary to its own index because a valid substring cannot cross it.

When a closing parenthesis matches an opening one, pop the opening index. The new top is the closest unmatched position to the left, so subtracting it from the current index gives the longest valid suffix ending here. Taking the maximum covers every possible ending.

Each index is pushed and popped at most once. Time is O(n) and auxiliary space is O(n).
