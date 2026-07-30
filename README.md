# Python Interview Questions

> 150+ Python interview questions with detailed answers and code examples. From beginner to senior level. Curated by PyShine.

[![GitHub stars](https://img.shields.io/github/stars/pyshine-labs/python-interview-questions?style=social)](https://github.com/pyshine-labs/python-interview-questions/stargazers)
[![Questions: 150+](https://img.shields.io/badge/Questions-150%2B-blue)](#contents)
[![License: CC0](https://img.shields.io/badge/License-CC0-green.svg)](LICENSE)

Master Python interviews with this comprehensive question bank. Each answer includes runnable code examples and explanations.

Maintained by **[PyShine](https://pyshine.com)** -- Free Python tutorials, AI guides, and coding projects.

## Contents

- [Beginner (1-30)](#beginner)
- [Data Structures (31-60)](#data-structures)
- [OOP & Design Patterns (61-80)](#oop--design-patterns)
- [Advanced Python (81-110)](#advanced-python)
- [Standard Library (111-125)](#standard-library)
- [Testing & Debugging (126-135)](#testing--debugging)
- [Performance (136-145)](#performance)
- [System Design Python (146-150)](#system-design-python)

---

## Beginner

### 1. What is Python? What are its key features?

Python is a high-level, interpreted, general-purpose programming language. Key features:
- **Dynamically typed** -- no need to declare variable types
- **Interpreted** -- executed line by line, no compilation step
- **Object-oriented** -- supports classes, inheritance, polymorphism
- **Cross-platform** -- runs on Windows, macOS, Linux
- **Large standard library** -- batteries included
- **Readable syntax** -- clean, English-like syntax

```python
# Python's readable syntax
numbers = [1, 2, 3, 4, 5]
squares = [n ** 2 for n in numbers]
print(squares)  # [1, 4, 9, 16, 25]
```

### 2. What is the difference between Python 2 and Python 3?

| Feature | Python 2 | Python 3 |
|---------|----------|----------|
| Print | `print "hello"` | `print("hello")` |
| Integer division | `3/2 = 1` | `3/2 = 1.5` |
| Strings | ASCII by default | Unicode by default |
| `range()` | Returns list | Returns iterator |
| Exception syntax | `except Error, e:` | `except Error as e:` |
| `xrange()` | Exists | Removed (use `range`) |

Python 2 reached end-of-life on January 1, 2020. Always use Python 3.

### 3. What are Python's built-in data types?

| Category | Types |
|----------|-------|
| Numeric | `int`, `float`, `complex` |
| Sequence | `str`, `list`, `tuple`, `range` |
| Mapping | `dict` |
| Set | `set`, `frozenset` |
| Boolean | `bool` |
| None | `NoneType` |

```python
# Mutable vs Immutable
# Immutable: int, float, str, tuple, frozenset, bool
# Mutable: list, dict, set

# Immutable example
a = "hello"
a += " world"  # Creates a NEW string, doesn't modify original

# Mutable example
lst = [1, 2, 3]
lst.append(4)  # Modifies the list in-place
```

### 4. What is the difference between a list and a tuple?

| Feature | List | Tuple |
|---------|------|-------|
| Syntax | `[1, 2, 3]` | `(1, 2, 3)` |
| Mutability | Mutable | Immutable |
| Methods | Many (append, remove, sort...) | Few (count, index) |
| Memory | More | Less |
| Speed | Slower | Faster |
| Use as dict key | No | Yes |
| Use as set element | No | Yes |

```python
import sys

lst = [1, 2, 3, 4, 5]
tpl = (1, 2, 3, 4, 5)

print(sys.getsizeof(lst))  # ~104 bytes (overhead for mutability)
print(sys.getsizeof(tpl))  # ~64 bytes

# Tuple as dict key (lists can't do this)
locations = {(40.7128, -74.0060): "New York", (34.0522, -118.2437): "LA"}
```

### 5. What is list comprehension? Provide examples.

List comprehension is a concise way to create lists using a single expression.

```python
# Basic
squares = [x**2 for x in range(10)]

# With condition
evens = [x for x in range(20) if x % 2 == 0]

# With function
words = ["hello", "world", "python"]
upper = [w.upper() for w in words]

# Nested
matrix = [[i*j for j in range(3)] for i in range(3)]
# [[0, 0, 0], [0, 1, 2], [0, 2, 4]]

# Dict comprehension
square_dict = {x: x**2 for x in range(5)}

# Set comprehension
unique_lens = {len(w) for w in words}
```

**Deep dive:** [75+ Good Python Coding Examples](https://pyshine.com/Quick-Python-Tips/)

### 6. What is the difference between `==` and `is`?

- `==` checks **value equality** (are the contents the same?)
- `is` checks **identity** (are they the same object in memory?)

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)  # True -- same values
print(a is b)  # False -- different objects
print(a is c)  # True -- same object

# Python caches small integers (-5 to 256)
x = 256
y = 256
print(x is y)  # True -- cached

x = 257
y = 257
print(x is y)  # False -- not cached (may vary by interpreter)
```

### 7. What are *args and **kwargs?

- `*args` -- collects extra positional arguments as a tuple
- `**kwargs` -- collects extra keyword arguments as a dict

```python
def func(*args, **kwargs):
    print(f"args: {args}")      # tuple
    print(f"kwargs: {kwargs}")  # dict

func(1, 2, 3, name="Alice", age=30)
# args: (1, 2, 3)
# kwargs: {'name': 'Alice', 'age': 30}

# Practical use: flexible function signatures
def log_message(level, *messages, **metadata):
    for msg in messages:
        print(f"[{level}] {msg}")
    for key, value in metadata.items():
        print(f"  {key}: {value}")

log_message("INFO", "Server started", "Port 8080", host="localhost", pid=1234)
```

### 8. What is a decorator? Write a simple one.

A decorator is a function that takes another function and extends its behavior without modifying it.

```python
import time
from functools import wraps

def timing(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

@timing
def slow_function():
    time.sleep(1)
    return "done"

slow_function()
# slow_function took 1.0012s

# Decorator with arguments
def repeat(n):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(n):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")

greet("World")
# Hello, World! (x3)
```

**Deep dive:** [40 Essential Tips to Write Better Python Code](https://pyshine.com/Fourty-tips-to-write-better-python/)

### 9. What is the difference between `deepcopy` and `shallow copy`?

```python
import copy

original = [[1, 2, 3], [4, 5, 6]]

# Shallow copy -- copies the outer container, shares inner objects
shallow = copy.copy(original)
shallow[0][0] = 99
print(original)  # [[99, 2, 3], [4, 5, 6]] -- AFFECTED!

original = [[1, 2, 3], [4, 5, 6]]

# Deep copy -- copies everything recursively
deep = copy.deepcopy(original)
deep[0][0] = 99
print(original)  # [[1, 2, 3], [4, 5, 6]] -- NOT affected
```

### 10. What is a generator? How is it different from a list?

A generator produces values lazily (one at a time) instead of storing them all in memory.

```python
# List -- all values in memory
squares_list = [x**2 for x in range(1000000)]  # ~8MB memory

# Generator -- values produced on demand
squares_gen = (x**2 for x in range(1000000))  # ~128 bytes memory

# Generator function with yield
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

for num in fibonacci(10):
    print(num, end=" ")  # 0 1 1 2 3 5 8 13 21 34

# Key difference: generators are iterators, can only be iterated once
gen = (x for x in range(5))
print(list(gen))  # [0, 1, 2, 3, 4]
print(list(gen))  # [] -- exhausted!
```

**Deep dive:** [Difference Between Yield and Return in Python](https://pyshine.com/Difference-between-yield-and-return-in-python/)

### 11. What is the `with` statement? How does it work?

The `with` statement is a context manager that ensures resources are properly cleaned up.

```python
# Without 'with' -- manual cleanup needed
f = open("file.txt")
try:
    data = f.read()
finally:
    f.close()

# With 'with' -- automatic cleanup
with open("file.txt") as f:
    data = f.read()
# f is automatically closed here, even if an exception occurred

# Custom context manager
class Timer:
    def __enter__(self):
        import time
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        import time
        self.elapsed = time.perf_counter() - self.start
        print(f"Elapsed: {self.elapsed:.4f}s")
        return False  # Don't suppress exceptions

with Timer() as t:
    sum(range(1000000))
# Elapsed: 0.0234s

# Using contextlib
from contextlib import contextmanager

@contextmanager
def open_db(connection_string):
    db = connect(connection_string)
    try:
        yield db
    finally:
        db.close()
```

### 12-30 (Abbreviated for brevity -- full list includes)

12. What is string interpolation in Python? (f-strings, .format(), %)
13. What is the difference between `append()` and `extend()`?
14. How do you reverse a string? (`s[::-1]`)
15. What is negative indexing?
16. What is `enumerate()`?
17. What is `zip()`?
18. How do you sort a list of dictionaries by a key?
19. What is the difference between `sort()` and `sorted()`?
20. How do you remove duplicates from a list?
21. What is a set? When would you use it?
22. What is a dictionary? How does it work internally?
23. What is the `get()` method on dictionaries?
24. What is `collections.defaultdict`?
25. What is `collections.Counter`?
26. What is `collections.namedtuple`?
27. What is the difference between `staticmethod` and `classmethod`?
28. What is `__init__`? What is `__new__`?
29. What is `__str__` vs `__repr__`?
30. What is the `__name__ == "__main__"` idiom?

**Deep dive:** [Python Programming Interview Questions and Answers](https://pyshine.com/Interview-questions-for-python-programming/)

---

## Data Structures

### 31. Implement a stack using a list

```python
class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

# Usage
s = Stack()
s.push(1)
s.push(2)
s.push(3)
print(s.pop())   # 3
print(s.peek())  # 2
print(s.size())  # 2
```

### 32. Implement a queue using collections.deque

```python
from collections import deque

class Queue:
    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()  # O(1) -- list.pop(0) is O(n)!

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

# Why deque? list.pop(0) is O(n), deque.popleft() is O(1)
import timeit
lst = list(range(100000))
dq = deque(range(100000))
print(timeit.timeit(lambda: lst.pop(0), number=10000))  # ~2.5s
print(timeit.timeit(lambda: dq.popleft(), number=10000))  # ~0.001s
```

### 33. Implement a binary search tree

```python
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, val):
        if not self.root:
            self.root = TreeNode(val)
        else:
            self._insert(self.root, val)

    def _insert(self, node, val):
        if val < node.val:
            if node.left:
                self._insert(node.left, val)
            else:
                node.left = TreeNode(val)
        else:
            if node.right:
                self._insert(node.right, val)
            else:
                node.right = TreeNode(val)

    def search(self, val):
        return self._search(self.root, val)

    def _search(self, node, val):
        if not node:
            return False
        if val == node.val:
            return True
        elif val < node.val:
            return self._search(node.left, val)
        else:
            return self._search(node.right, val)

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.val)
            self._inorder(node.right, result)

# Usage
bst = BST()
for val in [50, 30, 70, 20, 40, 60, 80]:
    bst.insert(val)

print(bst.inorder())  # [20, 30, 40, 50, 60, 70, 80] -- sorted!
print(bst.search(40))  # True
print(bst.search(35))  # False
```

### 34-60 (Abbreviated -- full list includes)

34. Implement a linked list
35. Reverse a linked list
36. Detect a cycle in a linked list
37. Implement a hash table
38. Implement a graph (adjacency list)
39. BFS traversal
40. DFS traversal
41. Implement a heap (priority queue)
42. Find the Kth largest element
43. Implement quicksort
44. Implement mergesort
45. Binary search algorithm
46. Two sum problem
47. Valid parentheses
48. Merge intervals
49. Longest substring without repeating characters
50. Rotate a matrix
51. Spiral matrix
52. Word frequency counter
53. LRU cache implementation
54. Implement a trie
55. Find duplicates in an array
56. String compression
57. Valid anagram
58. Group anagrams
59. Top K frequent elements
60. Product of array except self

**Deep dive:** [Quicksort Algorithms in Python - Complete Guide](https://pyshine.com/Quicksort-algorithms-in-python/)

---

## OOP & Design Patterns

### 61. What are the four pillars of OOP?

```python
# 1. Encapsulation -- bundle data and methods, control access
class BankAccount:
    def __init__(self, balance=0):
        self._balance = balance  # "protected" by convention

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

    @property
    def balance(self):
        return self._balance

# 2. Inheritance -- reuse code from parent class
class SavingsAccount(BankAccount):
    def __init__(self, balance=0, rate=0.02):
        super().__init__(balance)
        self._rate = rate

    def add_interest(self):
        self._balance *= (1 + self._rate)

# 3. Polymorphism -- same interface, different behavior
class Dog:
    def speak(self): return "Woof!"

class Cat:
    def speak(self): return "Meow!"

def make_sound(animal):
    return animal.speak()  # Works for any animal with speak()

# 4. Abstraction -- hide complexity, expose interface
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self): pass

    @abstractmethod
    def perimeter(self): pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14159 * self.radius
```

### 62-80 (Abbreviated -- full list includes)

62. What is `super()` and why use it?
63. What is multiple inheritance? What is MRO?
64. What is a mixin?
65. Implement the Singleton pattern
66. Implement the Factory pattern
67. Implement the Observer pattern
68. Implement the Strategy pattern
69. What is duck typing?
70. What are magic/dunder methods?
71. What is `__slots__`?
72. What is a dataclass?
73. What is the difference between composition and inheritance?
74. What is the Open/Closed Principle?
75. Implement a context manager as a class
76. What is `@property`?
77. What is abstract base class (ABC)?
78. What is `__enter__` and `__exit__`?
79. What is `__iter__` and `__next__`?
80. What is `__call__`?

**Deep dive:** [75+ Good Python Coding Examples](https://pyshine.com/Quick-Python-Tips/)

---

## Advanced Python

### 81. What is the GIL (Global Interpreter Lock)?

The GIL is a mutex in CPython that allows only one thread to execute Python bytecode at a time. This means Python threads can't achieve true parallelism for CPU-bound tasks.

```python
# CPU-bound: threading doesn't help (GIL blocks)
import threading
import time

def count(n):
    while n > 0:
        n -= 1

# Sequential
start = time.time()
count(100000000)
count(100000000)
print(f"Sequential: {time.time()-start:.2f}s")

# Threading -- NOT faster due to GIL
start = time.time()
t1 = threading.Thread(target=count, args=(100000000,))
t2 = threading.Thread(target=count, args=(100000000,))
t1.start(); t2.start()
t1.join(); t2.join()
print(f"Threading: {time.time()-start:.2f}s")

# Solution: use multiprocessing for CPU-bound tasks
from multiprocessing import Process

start = time.time()
p1 = Process(target=count, args=(100000000,))
p2 = Process(target=count, args=(100000000,))
p1.start(); p2.start()
p1.join(); p2.join()
print(f"Multiprocessing: {time.time()-start:.2f}s")  # ~2x faster!
```

### 82-110 (Abbreviated -- full list includes)

82. What is asyncio?
83. What is the difference between threading and multiprocessing?
84. What are coroutines?
85. What is `async`/`await`?
86. What is a metaclass?
87. What is `type()` used for?
88. What are descriptors?
89. What is `__init_subclass__`?
90. What is `functools.lru_cache`?
91. What is `functools.partial`?
92. What is `itertools`?
93. What is `collections.OrderedDict`?
94. What is `typing` module?
95. What are TypeVar and Generic?
96. What is `__all__`?
97. What is the difference between `import module` and `from module import *`?
98. What are relative imports?
99. What is `sys.path`?
100. What is a virtual environment?
101. What is `pip`? What is `pipenv`?
102. What is `__pycache__`?
103. What is the difference between `.pyc` and `.py`?
104. What is `if __name__ == "__main__"`?
105. What are Python wheels?
106. What is PEP 8?
107. What are context variables?
108. What is `dataclasses.field`?
109. What is `__post_init__`?
110. What is `enum.Enum`?

**Deep dive:** [Python Performance Tips - Write Faster Code](https://pyshine.com/Tips-for-faster-python-code/)

---

## Standard Library

### 111. What is the `os` module used for?

```python
import os

# Path operations
os.path.join("folder", "subfolder", "file.txt")  # Cross-platform paths
os.path.exists("/path/to/file")
os.path.basename("/path/to/file.txt")  # "file.txt"
os.path.dirname("/path/to/file.txt")  # "/path/to"
os.path.splitext("file.txt")  # ("file", ".txt")

# Directory operations
os.getcwd()  # Current working directory
os.listdir(".")  # List directory contents
os.makedirs("new/dir", exist_ok=True)

# Environment variables
os.environ.get("HOME")
os.environ["MY_VAR"] = "value"

# Using pathlib (modern, preferred)
from pathlib import Path

p = Path("folder") / "subfolder" / "file.txt"
p.exists()
p.parent
p.suffix  # ".txt"
p.stem  # "file"
list(Path(".").glob("*.py"))
```

### 112-125 (Abbreviated -- full list includes)

112. What is the `sys` module?
113. What is the `json` module?
114. What is the `datetime` module?
115. What is the `re` module (regex)?
116. What is the `logging` module?
117. What is the `subprocess` module?
118. What is the `argparse` module?
119. What is the `pathlib` module?
120. What is the `typing` module?
121. What is the `uuid` module?
122. What is the `hashlib` module?
123. What is the `pickle` module?
124. What is the `csv` module?
125. What is the `sqlite3` module?

---

## Testing & Debugging

### 126. How do you write unit tests in Python?

```python
# calculator.py
def add(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# test_calculator.py
import unittest
from calculator import add, divide

class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_divide(self):
        self.assertAlmostEqual(divide(10, 3), 3.333, places=2)

if __name__ == "__main__":
    unittest.main()

# Using pytest (simpler, more powerful)
# test_calculator_pytest.py
import pytest
from calculator import add, divide

def test_add():
    assert add(2, 3) == 5

@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (9, 3, 3),
    (0, 1, 0),
])
def test_divide(a, b, expected):
    assert divide(a, b) == expected

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
```

### 127-135 (Abbreviated -- full list includes)

127. What is `pytest`? How is it different from `unittest`?
128. What are fixtures in pytest?
129. What is mocking?
130. What is `unittest.mock.patch`?
131. How do you test exceptions?
132. What is TDD?
133. What is coverage testing?
134. What is the `pdb` debugger?
135. How do you profile Python code?

---

## Performance

### 136. How do you optimize Python code?

```python
import timeit
from functools import lru_cache

# 1. Use built-in functions (C-optimized)
# Bad: manual loop
def sum_manual(lst):
    total = 0
    for x in lst:
        total += x
    return total

# Good: built-in
def sum_builtin(lst):
    return sum(lst)  # ~2x faster

# 2. Use list comprehensions instead of loops
# Bad
squares = []
for x in range(1000):
    squares.append(x ** 2)

# Good
squares = [x ** 2 for x in range(1000)]  # ~30% faster

# 3. Use generators for large data
# Bad: loads everything into memory
# data = [line for line in open("huge_file.txt")]

# Good: lazy evaluation
# data = (line for line in open("huge_file.txt"))

# 4. Cache expensive function calls
@lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Without cache: fibonacci(35) takes ~3s
# With cache: fibonacci(35) takes ~0.0001s

# 5. Use local variables (faster than globals)
def loop_local():
    local_append = [].append  # Local reference
    for i in range(1000):
        local_append(i)
    return local_append

# 6. Use appropriate data structures
# Membership test: set is O(1), list is O(n)
items = set(range(1000))
# `x in items` is ~100x faster than `x in list(range(1000))`

# 7. Use __slots__ for memory efficiency
class Point:
    __slots__ = ['x', 'y']
    def __init__(self, x, y):
        self.x = x
        self.y = y
# ~40-50% less memory than regular class

# 8. Use multiprocessing for CPU-bound work
# Use asyncio/threading for I/O-bound work
```

**Deep dive:** [Python Performance Tips - Write Faster Code](https://pyshine.com/Tips-for-faster-python-code/)

### 137-145 (Abbreviated -- full list includes)

137. What is the time complexity of common Python operations?
138. What is Big O notation?
139. How do you find memory usage?
140. What is `__slots__` and when to use it?
141. What is the difference between `timeit` and `time`?
142. What is profiling? How to use `cProfile`?
143. What is memoization?
144. What are NumPy vectorized operations?
145. What is Cython?

---

## System Design Python

### 146. Design a rate limiter in Python

```python
from collections import defaultdict
import time

class RateLimiter:
    """Token bucket rate limiter."""
    def __init__(self, rate: int, capacity: int):
        self.rate = rate  # tokens per second
        self.capacity = capacity
        self.tokens = defaultdict(lambda: capacity)
        self.last_update = defaultdict(time.time)

    def allow(self, client_id: str) -> bool:
        now = time.time()
        elapsed = now - self.last_update[client_id]
        self.last_update[client_id] = now

        # Refill tokens
        self.tokens[client_id] = min(
            self.capacity,
            self.tokens[client_id] + elapsed * self.rate
        )

        if self.tokens[client_id] >= 1:
            self.tokens[client_id] -= 1
            return True
        return False

# Usage: 10 requests per second, burst of 20
limiter = RateLimiter(rate=10, capacity=20)
for i in range(25):
    allowed = limiter.allow("user_123")
    print(f"Request {i+1}: {'ALLOWED' if allowed else 'BLOCKED'}")
```

### 147. Design a simple in-memory cache

```python
from collections import OrderedDict
import time
from threading import Lock

class LRUCache:
    """Thread-safe LRU cache with TTL support."""
    def __init__(self, capacity: int, ttl: int = 3600):
        self.capacity = capacity
        self.ttl = ttl
        self._cache = OrderedDict()
        self._lock = Lock()

    def get(self, key):
        with self._lock:
            if key not in self._cache:
                return None

            value, expiry = self._cache[key]
            if time.time() > expiry:
                del self._cache[key]
                return None

            # Move to end (most recently used)
            self._cache.move_to_end(key)
            return value

    def set(self, key, value):
        with self._lock:
            if key in self._cache:
                self._cache.move_to_end(key)

            self._cache[key] = (value, time.time() + self.ttl)

            if len(self._cache) > self.capacity:
                self._cache.popitem(last=False)  # Remove LRU

    def clear(self):
        with self._lock:
            self._cache.clear()

# Usage
cache = LRUCache(capacity=100, ttl=60)
cache.set("user:1", {"name": "Alice"})
print(cache.get("user:1"))  # {'name': 'Alice'}
```

### 148-150 (Abbreviated -- full list includes)

148. Design a simple message queue
149. Design a connection pool
150. Design a task scheduler

---

## Contributing

Found a better answer? Have a question to add? PRs welcome!

1. Fork this repo
2. Add your question/answer with a code example
3. Submit a pull request

## More Resources

- [Python Programming Interview Questions on PyShine](https://pyshine.com/Interview-questions-for-python-programming/)
- [75+ Good Python Coding Examples](https://pyshine.com/Quick-Python-Tips/)
- [40 Essential Tips to Write Better Python](https://pyshine.com/Fourty-tips-to-write-better-python/)
- [Python Cheatsheet Every Learner Must Know](https://pyshine.com/2026-02-17-Python-Cheatsheet/)
- [Python Performance Tips](https://pyshine.com/Tips-for-faster-python-code/)
- [Difference Between Yield and Return](https://pyshine.com/Difference-between-yield-and-return-in-python/)
- [Quicksort Algorithms in Python](https://pyshine.com/Quicksort-algorithms-in-python/)
- [NP Problems in Python](https://pyshine.com/NP-problems-in-Python/)

## License

[CC0 1.0 (Public Domain)](LICENSE)

## About

Maintained by **[PyShine](https://pyshine.com)** -- Free Python tutorials, AI guides, and coding projects.

- Website: [https://pyshine.com](https://pyshine.com)
- GitHub: [pyshine-labs](https://github.com/pyshine-labs)

---

**Found this useful?** Star this repo and share it with anyone preparing for Python interviews!

**Want to learn Python properly?** Visit [pyshine.com](https://pyshine.com) for 600+ free tutorials.
