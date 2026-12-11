import pytest
from pack.sort import insertion, merged


@pytest.mark.parametrize("sort", [insertion, merged])
@pytest.mark.parametrize("a", [
    [],
    [1],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [3, 1, 3, 2, 1],
    [-5, -2, 0, 3, -1],
    [5, 5, 5, 5],
    [8, 2, 7, 1, 4, 3, 6]
])
def test_sort(sort, a):
    b = a.copy()
    result = sort(b)

    if result is None:
        result = b

    assert result == sorted(a)
