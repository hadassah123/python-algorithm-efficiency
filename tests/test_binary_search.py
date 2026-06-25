import os
import sys

# Ensure parent directory (module files) are importable
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from binary_search import binary_search


def test_found():
    arr = [1, 2, 3, 4, 5]
    assert binary_search(arr, 3) == 2


def test_not_found():
    arr = [1, 2, 3, 4, 5]
    assert binary_search(arr, 6) == -1


def test_empty():
    assert binary_search([], 1) == -1
