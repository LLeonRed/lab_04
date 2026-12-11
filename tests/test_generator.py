import pytest
from pack.generator import *


@pytest.mark.parametrize("gen", [
    generator_random,
    generator_sort,
    generator_revert,
    generator_almost,
    random_duplicates
])
@pytest.mark.parametrize("n", [0, 1, 100])
def test_size(gen, n):
    assert len(gen(n)) == n


def test_sorted():
    a = generator_sort(100)
    assert a == sorted(a)


def test_reversed():
    a = generator_revert(100)
    assert a == sorted(a, reverse=True)


def test_duplicates():
    a = random_duplicates(100)
    assert len(set(a)) < len(a)


@pytest.mark.parametrize("gen", [
    generator_random,
    generator_almost,
    random_duplicates
])
def test_seed(gen):
    assert gen(100, seed=21) == gen(100, seed=21)
