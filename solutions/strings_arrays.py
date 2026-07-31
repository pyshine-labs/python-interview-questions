"""
String and Array interview problems.

Tutorial: https://pyshine.com/Interview-questions-for-python-programming/
"""

from typing import List, Dict
from collections import defaultdict, Counter


def reverse_string(s: str) -> str:
    """Reverse a string without using slicing [::-1]."""
    chars = list(s)
    left, right = 0, len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    return "".join(chars)


def is_palindrome(s: str) -> bool:
    """Check if string is a palindrome, ignoring non-alphanumeric and case."""
    filtered = [c.lower() for c in s if c.isalnum()]
    left, right = 0, len(filtered) - 1
    while left < right:
        if filtered[left] != filtered[right]:
            return False
        left += 1
        right -= 1
    return True


def is_anagram(s1: str, s2: str) -> bool:
    """Check if two strings are anagrams."""
    if len(s1) != len(s2):
        return False
    return Counter(s1) == Counter(s2)


def first_unique_char(s: str) -> int:
    """Return index of first non-repeating character, or -1."""
    counts = Counter(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1


def longest_substring_no_repeat(s: str) -> int:
    """Length of longest substring without repeating characters. Sliding window."""
    seen: Dict[str, int] = {}
    max_len = 0
    left = 0
    for right, ch in enumerate(s):
        if ch in seen and seen[ch] >= left:
            left = seen[ch] + 1
        seen[ch] = right
        max_len = max(max_len, right - left + 1)
    return max_len


def longest_palindrome(s: str) -> str:
    """Find longest palindromic substring. Expand around center."""
    if not s:
        return ""

    def expand(left: int, right: int) -> str:
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1:right]

    best = ""
    for i in range(len(s)):
        odd = expand(i, i)
        even = expand(i, i + 1)
        if len(odd) > len(best):
            best = odd
        if len(even) > len(best):
            best = even
    return best


def group_anagrams(words: List[str]) -> List[List[str]]:
    """Group anagrams together."""
    groups: Dict[tuple, List[str]] = defaultdict(list)
    for word in words:
        key = tuple(sorted(word))
        groups[key].append(word)
    return list(groups.values())


def valid_parentheses(s: str) -> bool:
    """Check if parentheses/brackets are balanced."""
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}
    for ch in s:
        if ch in pairs.values():
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


def max_subarray_sum(nums: List[int]) -> int:
    """Maximum subarray sum (Kadane's algorithm)."""
    if not nums:
        return 0
    best = current = nums[0]
    for num in nums[1:]:
        current = max(num, current + num)
        best = max(best, current)
    return best


def rotate_array(nums: List[int], k: int) -> List[int]:
    """Rotate array to the right by k steps. Returns new list."""
    if not nums:
        return []
    n = len(nums)
    k = k % n
    return nums[-k:] + nums[:-k] if k else nums.copy()
