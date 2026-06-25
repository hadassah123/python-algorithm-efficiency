import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fibonacci_optimization import fib_iter, fib_memo


def test_fib_small():
    assert fib_iter(0) == 0
    assert fib_iter(1) == 1
    assert fib_iter(5) == 5


def test_fib_memo():
    assert fib_memo(10) == 55
