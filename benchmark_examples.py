import timeit
from sorting_algorithms import merge_sort
from fibonacci_optimization import fib_iter


def time_merge_sort(n=1000, repeats=3):
    setup = "from random import randint; data=[randint(0,1000) for _ in range(%d)]" % n
    stmt = "from sorting_algorithms import merge_sort; merge_sort(data)"
    print(timeit.repeat(stmt=stmt, setup=setup, repeat=repeats, number=1))


def time_fib(n=20, repeats=5):
    print(timeit.repeat(stmt=f"from fibonacci_optimization import fib_iter; fib_iter({n})", repeat=repeats, number=1))


if __name__ == "__main__":
    print('Merge sort timings:')
    time_merge_sort(2000, 3)
    print('Fibonacci timings:')
    time_fib(25, 5)
