"""Run with:  python3 problem1/test_solution.py   (no extra packages needed)"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from solution import length_of_longest_substring as f


def brute(s):
    best = 0
    for i in range(len(s)):
        for j in range(i, len(s)):
            if len(set(s[i:j + 1])) == j - i + 1:
                best = max(best, j - i + 1)
    return best


CASES = {"": 0, "abcabcbb": 3, "bbbbb": 1, "pwwkew": 3, "a": 1, "abba": 2, "dvdf": 3,
         "a b c": 3, "aA": 2, "12!@12": 4, " ": 1, "tmmzuxt": 5, "abcdef": 6}

for text, expected in CASES.items():
    assert f(text) == expected, (text, f(text), expected)

checked = 0
for n in range(8):
    for t in itertools.product("abc", repeat=n):
        s = "".join(t)
        assert f(s) == brute(s), s
        checked += 1

print(f"OK: {len(CASES)} known cases + {checked} exhaustive inputs match brute force")
