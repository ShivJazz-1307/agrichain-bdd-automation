"""Problem 1: length of the longest substring without repeating characters.

Sliding window, O(n) time, O(k) space (k = distinct characters).
Also used by the tests as the oracle that computes expected output.
"""


def length_of_longest_substring(s: str) -> int:
    last_seen = {}          # char -> last index where it appeared
    start = best = 0        # window is s[start..i]
    for i, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= start:
            start = last_seen[ch] + 1   # jump past the previous duplicate
        last_seen[ch] = i
        best = max(best, i - start + 1)
    return best


if __name__ == "__main__":
    for text in ["abcabcbb", "bbbbb", "pwwkew", "", "abba", "dvdf"]:
        print(f"{text!r:12} -> {length_of_longest_substring(text)}")
