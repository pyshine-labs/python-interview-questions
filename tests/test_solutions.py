"""
Comprehensive tests for all interview question solutions.

Run:  python tests/test_solutions.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from solutions.strings_arrays import (
    reverse_string, is_palindrome, is_anagram, first_unique_char,
    longest_substring_no_repeat, longest_palindrome, group_anagrams,
    valid_parentheses, max_subarray_sum, rotate_array,
)
from solutions.linked_list_problems import (
    ListNode, reverse_list, has_cycle, merge_two_lists, middle_node, remove_nth_from_end,
)
from solutions.tree_problems import (
    TreeNode, max_depth, invert_tree, level_order, is_symmetric, same_tree,
)
from solutions.math_misc import (
    two_sum, two_sum_dict, fizzbuzz, factorial, is_prime, primes_up_to,
    gcd, lcm, reverse_integer, is_armstrong, fib_iterative,
)


# ======================================================================
# STRING / ARRAY TESTS
# ======================================================================

def test_reverse_string():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("Python") == "nohtyP"
    assert reverse_string("") == ""
    assert reverse_string("a") == "a"


def test_is_palindrome():
    assert is_palindrome("racecar") is True
    assert is_palindrome("A man a plan a canal Panama") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("Was it a car or a cat I saw?") is True


def test_is_anagram():
    assert is_anagram("listen", "silent") is True
    assert is_anagram("triangle", "integral") is True
    assert is_anagram("hello", "world") is False
    assert is_anagram("aabb", "abab") is True


def test_first_unique_char():
    assert first_unique_char("leetcode") == 0
    assert first_unique_char("loveleetcode") == 2
    assert first_unique_char("aabb") == -1


def test_longest_substring_no_repeat():
    assert longest_substring_no_repeat("abcabcbb") == 3
    assert longest_substring_no_repeat("bbbbb") == 1
    assert longest_substring_no_repeat("pwwkew") == 3
    assert longest_substring_no_repeat("") == 0


def test_longest_palindrome():
    assert longest_palindrome("babad") in ("bab", "aba")
    assert longest_palindrome("cbbd") == "bb"
    assert longest_palindrome("a") == "a"
    assert longest_palindrome("") == ""


def test_group_anagrams():
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    # Convert each group to a set for comparison
    groups_as_sets = [set(g) for g in result]
    assert {"eat", "tea", "ate"} in groups_as_sets
    assert {"tan", "nat"} in groups_as_sets
    assert {"bat"} in groups_as_sets
    assert len(result) == 3


def test_valid_parentheses():
    assert valid_parentheses("()") is True
    assert valid_parentheses("()[]{}") is True
    assert valid_parentheses("(]") is False
    assert valid_parentheses("([)]") is False
    assert valid_parentheses("{[]}") is True
    assert valid_parentheses("") is True
    assert valid_parentheses("(") is False


def test_max_subarray_sum():
    assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray_sum([1]) == 1
    assert max_subarray_sum([5, 4, -1, 7, 8]) == 23
    assert max_subarray_sum([-1, -2, -3]) == -1


def test_rotate_array():
    assert rotate_array([1, 2, 3, 4, 5, 6, 7], 3) == [5, 6, 7, 1, 2, 3, 4]
    assert rotate_array([-1, -100, 3, 99], 2) == [3, 99, -1, -100]
    assert rotate_array([1, 2, 3], 0) == [1, 2, 3]
    assert rotate_array([1, 2, 3], 3) == [1, 2, 3]  # full rotation


# ======================================================================
# LINKED LIST TESTS
# ======================================================================

def test_list_node_from_to_list():
    head = ListNode.from_list([1, 2, 3])
    assert head.to_list() == [1, 2, 3]


def test_reverse_list():
    head = ListNode.from_list([1, 2, 3, 4, 5])
    reversed_head = reverse_list(head)
    assert reversed_head.to_list() == [5, 4, 3, 2, 1]


def test_reverse_list_single():
    head = ListNode.from_list([42])
    assert reverse_list(head).to_list() == [42]


def test_reverse_list_empty():
    assert reverse_list(None) is None


def test_has_cycle_no_cycle():
    head = ListNode.from_list([1, 2, 3, 4])
    assert has_cycle(head) is False


def test_has_cycle_with_cycle():
    # Create 1 -> 2 -> 3 -> 4 -> 2 (cycle back to node 2)
    n1 = ListNode(1)
    n2 = ListNode(2)
    n3 = ListNode(3)
    n4 = ListNode(4)
    n1.next = n2
    n2.next = n3
    n3.next = n4
    n4.next = n2  # cycle
    assert has_cycle(n1) is True


def test_merge_two_lists():
    l1 = ListNode.from_list([1, 2, 4])
    l2 = ListNode.from_list([1, 3, 4])
    merged = merge_two_lists(l1, l2)
    assert merged.to_list() == [1, 1, 2, 3, 4, 4]


def test_merge_one_empty():
    l1 = ListNode.from_list([1, 2, 3])
    assert merge_two_lists(l1, None).to_list() == [1, 2, 3]
    assert merge_two_lists(None, l1).to_list() == [1, 2, 3]


def test_middle_node():
    head = ListNode.from_list([1, 2, 3, 4, 5])
    assert middle_node(head).val == 3


def test_middle_node_even():
    head = ListNode.from_list([1, 2, 3, 4, 5, 6])
    assert middle_node(head).val == 4  # second middle


def test_remove_nth_from_end():
    head = ListNode.from_list([1, 2, 3, 4, 5])
    new_head = remove_nth_from_end(head, 2)
    assert new_head.to_list() == [1, 2, 3, 5]


def test_remove_nth_from_end_first():
    head = ListNode.from_list([1, 2, 3])
    new_head = remove_nth_from_end(head, 3)
    assert new_head.to_list() == [2, 3]


def test_remove_nth_single():
    head = ListNode.from_list([1])
    new_head = remove_nth_from_end(head, 1)
    assert new_head is None


# ======================================================================
# TREE TESTS
# ======================================================================

def test_tree_from_list():
    root = TreeNode.from_list([1, 2, 3, 4, 5])
    assert root.val == 1
    assert root.left.val == 2
    assert root.right.val == 3
    assert root.left.left.val == 4
    assert root.left.right.val == 5


def test_max_depth():
    root = TreeNode.from_list([3, 9, 20, None, None, 15, 7])
    assert max_depth(root) == 3
    assert max_depth(None) == 0
    assert max_depth(TreeNode(5)) == 1


def test_invert_tree():
    root = TreeNode.from_list([4, 2, 7, 1, 3, 6, 9])
    inverted = invert_tree(root)
    assert level_order(inverted) == [[4], [7, 2], [9, 6, 3, 1]]


def test_level_order():
    root = TreeNode.from_list([3, 9, 20, None, None, 15, 7])
    assert level_order(root) == [[3], [9, 20], [15, 7]]


def test_level_order_empty():
    assert level_order(None) == []


def test_is_symmetric_true():
    #     1
    #    / \
    #   2   2
    #  / \ / \
    # 3  4 4  3
    root = TreeNode.from_list([1, 2, 2, 3, 4, 4, 3])
    assert is_symmetric(root) is True


def test_is_symmetric_false():
    #     1
    #    / \
    #   2   2
    #    \   \
    #     3   3
    root = TreeNode.from_list([1, 2, 2, None, 3, None, 3])
    assert is_symmetric(root) is False


def test_same_tree():
    t1 = TreeNode.from_list([1, 2, 3])
    t2 = TreeNode.from_list([1, 2, 3])
    assert same_tree(t1, t2) is True


def test_different_trees():
    t1 = TreeNode.from_list([1, 2])
    t2 = TreeNode.from_list([1, None, 2])
    assert same_tree(t1, t2) is False


def test_same_tree_both_none():
    assert same_tree(None, None) is True


# ======================================================================
# MATH / MISC TESTS
# ======================================================================

def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)


def test_two_sum_dict():
    assert two_sum_dict([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum_dict([3, 2, 4], 6) == (1, 2)


def test_two_sum_dict_no_solution():
    try:
        two_sum_dict([1, 2], 99)
        assert False
    except ValueError:
        pass


def test_fizzbuzz():
    result = fizzbuzz(15)
    assert result[0] == "1"
    assert result[2] == "Fizz"
    assert result[4] == "Buzz"
    assert result[14] == "FizzBuzz"
    assert len(result) == 15


def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(10) == 3628800


def test_factorial_negative():
    try:
        factorial(-1)
        assert False
    except ValueError:
        pass


def test_is_prime():
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(17) is True
    assert is_prime(1) is False
    assert is_prime(0) is False
    assert is_prime(-7) is False


def test_primes_up_to():
    assert primes_up_to(10) == [2, 3, 5, 7]
    assert primes_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]
    assert primes_up_to(1) == []


def test_gcd():
    assert gcd(12, 8) == 4
    assert gcd(54, 24) == 6
    assert gcd(7, 13) == 1
    assert gcd(0, 5) == 5


def test_lcm():
    assert lcm(4, 6) == 12
    assert lcm(5, 7) == 35
    assert lcm(0, 5) == 0


def test_reverse_integer():
    assert reverse_integer(123) == 321
    assert reverse_integer(-123) == -321
    assert reverse_integer(120) == 21
    assert reverse_integer(0) == 0


def test_is_armstrong():
    assert is_armstrong(153) is True   # 1^3 + 5^3 + 3^3 = 153
    assert is_armstrong(370) is True
    assert is_armstrong(9474) is True  # 4-digit
    assert is_armstrong(123) is False
    assert is_armstrong(0) is True


def test_fib_iterative():
    assert fib_iterative(0) == 0
    assert fib_iterative(1) == 1
    assert fib_iterative(10) == 55
    assert fib_iterative(20) == 6765


# ======================================================================
# RUN TESTS
# ======================================================================

if __name__ == "__main__":
    import traceback

    test_funcs = [
        (name, obj) for name, obj in sorted(globals().items())
        if name.startswith("test_") and callable(obj)
    ]

    passed = 0
    failed = 0

    for name, func in test_funcs:
        try:
            func()
            print(f"  PASS  {name}")
            passed += 1
        except Exception as e:
            print(f"  FAIL  {name}: {e}")
            traceback.print_exc()
            failed += 1

    print(f"\n{'='*60}")
    print(f"  Results: {passed} passed, {failed} failed, {passed+failed} total")
    print(f"{'='*60}")

    sys.exit(0 if failed == 0 else 1)
