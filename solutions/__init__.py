"""
Common Python interview questions with solutions.

Tutorial: https://pyshine.com/Interview-questions-for-python-programming/
"""

from .strings_arrays import (
    reverse_string, is_palindrome, is_anagram, first_unique_char,
    longest_substring_no_repeat, longest_palindrome, group_anagrams,
    valid_parentheses, max_subarray_sum, rotate_array,
)
from .linked_list_problems import (
    ListNode, reverse_list, has_cycle, merge_two_lists, middle_node, remove_nth_from_end,
)
from .tree_problems import (
    TreeNode, max_depth, invert_tree, level_order, is_symmetric, same_tree,
)
from .math_misc import (
    two_sum, two_sum_dict, fizzbuzz, factorial, is_prime, primes_up_to,
    gcd, lcm, reverse_integer, is_armstrong, fib_iterative,
)

__all__ = [
    # Strings & Arrays
    "reverse_string", "is_palindrome", "is_anagram", "first_unique_char",
    "longest_substring_no_repeat", "longest_palindrome", "group_anagrams",
    "valid_parentheses", "max_subarray_sum", "rotate_array",
    # Linked Lists
    "ListNode", "reverse_list", "has_cycle", "merge_two_lists", "middle_node", "remove_nth_from_end",
    # Trees
    "TreeNode", "max_depth", "invert_tree", "level_order", "is_symmetric", "same_tree",
    # Math & Misc
    "two_sum", "two_sum_dict", "fizzbuzz", "factorial", "is_prime", "primes_up_to",
    "gcd", "lcm", "reverse_integer", "is_armstrong", "fib_iterative",
]
