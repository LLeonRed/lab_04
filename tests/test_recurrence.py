import pytest
from pack.recur import ladder_iter, ladder_recur


@pytest.mark.parametrize("func", [
    ladder_iter,
    ladder_recur
])
@pytest.mark.parametrize("a, result", [
    (1, 1),
    (2, 2),
    (16, 1597),
    (3, 3),
    (4, 5),
    (5, 8)
])
def test_gcd(func, a, result):
    assert func(a) == result


def test_error():
    with pytest.raises(TypeError):
        ladder_recur("a", 5)
