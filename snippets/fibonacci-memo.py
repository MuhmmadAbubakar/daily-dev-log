# Fibonacci with memoisation: cache results so each value is
# computed once. Time O(n), space O(n). Plain recursion is O(2^n).
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print([fib(i) for i in range(10)])  # 0 1 1 2 3 5 8 13 21 34
