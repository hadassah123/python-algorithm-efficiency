from collections import Counter


def count_duplicates(iterable):
    """Return a dict of items that appear more than once with their counts."""
    c = Counter(iterable)
    return {item: cnt for item, cnt in c.items() if cnt > 1}
