from time import perf_counter
import csv

from pack.sort import insertion, merged
from pack.generator import *

def benchmark(func, a):
    t = 0
    for i in range(5):
        b = a.copy()
        start = perf_counter()
        func(b)
        t += perf_counter() - start
    return t / 5

sizes = [100, 1000, 10000]
sorts = [insertion, merged]
generators = [
    generator_random,
    generator_sort,
    generator_revert,
    generator_almost,
    random_duplicates
]
with open("results.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["sort", "generator", "size", "time"])
    for n in sizes:
        for g in generators:
            a = g(n)
            for s in sorts:
                t = benchmark(s, a)
                writer.writerow([s.__name__, g.__name__, n, t])