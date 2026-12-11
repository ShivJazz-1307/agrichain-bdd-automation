"""Problem 1: length of the longest substring without repeating characters.

Standalone answer. It does not import from, or get imported by, the Selenium/Behave
framework, so it cannot affect those tests.

Approach: sliding window. `last_seen` maps each character to the last index where it
appeared. When a character repeats inside the current window, the window start jumps
just past its previous position. O(n) time, O(k) space (k = distinct characters).
"""


def length_of_longest_substring(s: str) -> int:
    last_seen, start, best = {}, 0, 0
    for i, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= start:
            start = last_seen[ch] + 1
        last_seen[ch] = i
        best = max(best, i - start + 1)
    return best


if __name__ == "__main__":
    for text in ["abcabcbb", "bbbbb", "pwwkew", "", "abba", "dvdf"]:
        print(f"{text!r:12} -> {length_of_longest_substring(text)}")
