# Python Interview Questions — Solved & Tested

> **30+ classic coding interview problems** with clean Python solutions and 46 passing tests.

[![Tests](https://img.shields.io/badge/tests-46%20passing-brightgreen)]()
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)]()
[![License](https://img.shields.io/badge/license-MIT-green)]()

## Why this repo?

- **30+ problems** covering strings, arrays, linked lists, trees, and math
- **Two approaches shown** for many problems (brute force + optimized)
- **46 passing tests** verify every solution
- **Zero dependencies** — pure Python standard library
- Clean, well-commented code you can actually learn from

Perfect for **coding interview prep** at FAANG and other tech companies.

## Quick Start

```bash
git clone https://github.com/pyshine-labs/python-interview-questions.git
cd python-interview-questions
python tests/test_solutions.py
```

## Problems Included

### Strings & Arrays

| Problem | Solution | Difficulty |
|---------|----------|------------|
| Reverse String | [strings_arrays.py](solutions/strings_arrays.py) | Easy |
| Valid Palindrome | [strings_arrays.py](solutions/strings_arrays.py) | Easy |
| Valid Anagram | [strings_arrays.py](solutions/strings_arrays.py) | Easy |
| First Unique Character | [strings_arrays.py](solutions/strings_arrays.py) | Easy |
| Longest Substring Without Repeating | [strings_arrays.py](solutions/strings_arrays.py) | Medium |
| Longest Palindromic Substring | [strings_arrays.py](solutions/strings_arrays.py) | Medium |
| Group Anagrams | [strings_arrays.py](solutions/strings_arrays.py) | Medium |
| Valid Parentheses | [strings_arrays.py](solutions/strings_arrays.py) | Easy |
| Maximum Subarray (Kadane) | [strings_arrays.py](solutions/strings_arrays.py) | Easy |
| Rotate Array | [strings_arrays.py](solutions/strings_arrays.py) | Easy |

### Linked Lists

| Problem | Solution | Difficulty |
|---------|----------|------------|
| Reverse Linked List | [linked_list_problems.py](solutions/linked_list_problems.py) | Easy |
| Linked List Cycle | [linked_list_problems.py](solutions/linked_list_problems.py) | Easy |
| Merge Two Sorted Lists | [linked_list_problems.py](solutions/linked_list_problems.py) | Easy |
| Middle of Linked List | [linked_list_problems.py](solutions/linked_list_problems.py) | Easy |
| Remove Nth From End | [linked_list_problems.py](solutions/linked_list_problems.py) | Medium |

### Trees

| Problem | Solution | Difficulty |
|---------|----------|------------|
| Maximum Depth of Tree | [tree_problems.py](solutions/tree_problems.py) | Easy |
| Invert Binary Tree | [tree_problems.py](solutions/tree_problems.py) | Easy |
| Level Order Traversal | [tree_problems.py](solutions/tree_problems.py) | Medium |
| Symmetric Tree | [tree_problems.py](solutions/tree_problems.py) | Easy |
| Same Tree | [tree_problems.py](solutions/tree_problems.py) | Easy |

### Math & Misc

| Problem | Solution | Difficulty |
|---------|----------|------------|
| Two Sum (brute + hash) | [math_misc.py](solutions/math_misc.py) | Easy |
| FizzBuzz | [math_misc.py](solutions/math_misc.py) | Easy |
| Factorial | [math_misc.py](solutions/math_misc.py) | Easy |
| Prime Check | [math_misc.py](solutions/math_misc.py) | Easy |
| Sieve of Eratosthenes | [math_misc.py](solutions/math_misc.py) | Easy |
| GCD / LCM | [math_misc.py](solutions/math_misc.py) | Easy |
| Reverse Integer | [math_misc.py](solutions/math_misc.py) | Easy |
| Armstrong Number | [math_misc.py](solutions/math_misc.py) | Easy |
| Fibonacci (iterative) | [math_misc.py](solutions/math_misc.py) | Easy |

## Code Examples

### Two Sum — Two Approaches

```python
from solutions.math_misc import two_sum, two_sum_dict

# Brute force O(n^2)
print(two_sum([2, 7, 11, 15], 9))  # (0, 1)

# Hash map O(n) — preferred
print(two_sum_dict([2, 7, 11, 15], 9))  # (0, 1)
```

### Longest Palindromic Substring

```python
from solutions.strings_arrays import longest_palindrome

print(longest_palindrome("babad"))  # "bab" or "aba"
print(longest_palindrome("cbbd"))   # "bb"
```

### Linked List Cycle Detection (Floyd's Algorithm)

```python
from solutions.linked_list_problems import ListNode, has_cycle

# 1 -> 2 -> 3 -> 4 -> 2 (cycle)
n1, n2, n3, n4 = ListNode(1), ListNode(2), ListNode(3), ListNode(4)
n1.next, n2.next, n3.next, n4.next = n2, n3, n4, n2

print(has_cycle(n1))  # True — O(n) time, O(1) space
```

### Tree Level Order Traversal

```python
from solutions.tree_problems import TreeNode, level_order

root = TreeNode.from_list([3, 9, 20, None, None, 15, 7])
print(level_order(root))  # [[3], [9, 20], [15, 7]]
```

## Run Tests

```bash
python tests/test_solutions.py
# or
python -m pytest tests/ -v
```

## Project Structure

```
python-interview-questions/
├── solutions/
│   ├── strings_arrays.py        # 10 string/array problems
│   ├── linked_list_problems.py  # 5 linked list problems
│   ├── tree_problems.py         # 5 tree problems
│   └── math_misc.py             # 10 math/misc problems
└── tests/
    └── test_solutions.py        # 46 tests
```

## Learn More

Master Python with tutorials from **[pyshine.com](https://pyshine.com)**:

- [Interview Questions for Python Programming](https://pyshine.com/Interview-questions-for-python-programming/)
- [Learn Python - Part 01](https://pyshine.com/Learn-Python-Part-01/)
- [Quick Python Tips](https://pyshine.com/Quick-Python-Tips/)
- [Tips for Faster Python Code](https://pyshine.com/Tips-for-faster-python-code/)
- [40 Tips to Write Better Python](https://pyshine.com/Fourty-tips-to-write-better-python/)
- [Python Tips You Must Know](https://pyshine.com/Python-tips-you-must-know/)
- [Python Cheatsheet](https://pyshine.com/2026-02-17-Python-Cheatsheet/)
- [Quicksort Algorithms in Python](https://pyshine.com/Quicksort-algorithms-in-python/)
- [Difference Between yield and return in Python](https://pyshine.com/Difference-between-yield-and-return-in-python/)
- [Python Application Frameworks](https://pyshine.com/Python-Application-Frameworks-That-Boost-Your-Job-Prospects/)
- [How to Earn Money with Python Skills](https://pyshine.com/How-to-earn-money-online-using-python-programming-skills/)

## Contributing

1. Fork the repo
2. Add a problem with solution and tests
3. **All tests must pass**: `python tests/test_solutions.py`
4. Submit a pull request

## License

MIT — free to use, modify, and distribute.

---

**More tutorials at [pyshine.com](https://pyshine.com)**
