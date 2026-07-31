"""
Math and miscellaneous interview problems.

Tutorial: https://pyshine.com/Interview-questions-for-python-programming/
"""

from typing import List, Tuple
from math import isqrt


def two_sum(nums: List[int], target: int) -> Tuple[int, int]:
    """Brute force two sum. Returns indices. O(n^2)."""
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return (i, j)
    raise ValueError("No two sum solution")


def two_sum_dict(nums: List[int], target: int) -> Tuple[int, int]:
    """Hash-map two sum. O(n)."""
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return (seen[complement], i)
        seen[num] = i
    raise ValueError("No two sum solution")


def fizzbuzz(n: int) -> List[str]:
    """Classic FizzBuzz."""
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


def factorial(n: int) -> int:
    """Factorial (iterative)."""
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_prime(n: int) -> bool:
    """Check if n is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, isqrt(n) + 1, 2):
        if n % i == 0:
            return False
    return True


def primes_up_to(n: int) -> List[int]:
    """Sieve of Eratosthenes. Returns all primes <= n."""
    if n < 2:
        return []
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return [i for i, is_p in enumerate(sieve) if is_p]


def gcd(a: int, b: int) -> int:
    """Greatest common divisor (Euclidean)."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """Least common multiple."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def reverse_integer(n: int) -> int:
    """Reverse digits of an integer. Sign preserved."""
    sign = -1 if n < 0 else 1
    reversed_str = str(abs(n))[::-1]
    return sign * int(reversed_str)


def is_armstrong(n: int) -> bool:
    """Check if n is an Armstrong number (narcissistic)."""
    if n < 0:
        return False
    digits = [int(d) for d in str(n)]
    power = len(digits)
    return sum(d ** power for d in digits) == n


def fib_iterative(n: int) -> int:
    """Nth Fibonacci number (iterative)."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    prev, curr = 0, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr
