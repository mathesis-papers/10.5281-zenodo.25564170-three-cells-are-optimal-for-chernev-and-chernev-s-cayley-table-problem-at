"""Counts of pairs of products in the two groups of order 25."""
from collections import Counter
from itertools import product


def count(add):
    cells = [(a, b, add(a, b)) for a, b in product(range(25), repeat=2)]
    counts = Counter()
    for first, second in product(cells, repeat=2):
        row = first + second
        counts[tuple(row.index(x) for x in row)] += 1
    starts = []
    for a in range(25):
        b = add(a, a)
        c = add(b, b)
        d = add(c, b)
        if len({a, b, c, d}) == 4:
            starts.append(a)
    return counts, starts


def cyclic(a, b):
    return (a + b) % 25


def plane(a, b):
    return (a + b) % 5 + 5 * ((a // 5 + b // 5) % 5)


p, x = count(cyclic)
q, y = count(plane)
assert sum(p.values()) == sum(q.values()) == 25**4
assert p == q and len(p) == 109
assert x == [a for a in range(25) if a % 5] and not y
print("Ordered pairs per group", sum(p.values()))
print("Distinct patterns", len(p), len(q))
print("Patterns with unequal multiplicities", sum(p[k] != q[k] for k in p.keys() | q.keys()))
print("Three-cell starting values", len(x), len(y))


def balanced(a):
    low = (a + 2) % 5 - 2
    return low % 5 + 5 * (((a - low) // 5) % 5)


def diagonal_map():
    # Each block of four consecutive powers maps to a doubling orbit.
    source = [pow(2, j, 25) for j in range(20)] + [5, 10, 20, 15]
    image = []
    for start in range(1, 25):
        if start in image:
            continue
        t = start
        for _ in range(4):
            image.append(t)
            t = plane(t, t)
        assert t == start
    return dict(zip(source + [0], image + [0]))


d = diagonal_map()
assert set(d) == set(d.values()) == {balanced(a) for a in range(25)} == set(range(25))
common = sum(balanced(cyclic(a, b)) == plane(balanced(a), balanced(b))
             for a, b in product(range(25), repeat=2))
diag = sum(d[cyclic(a, a)] == plane(d[a], d[a]) for a in range(25))
assert common == 475 and diag == 20
print("Balanced-digit agreements", common)
print("Diagonal agreements in the cycle matching", diag)
