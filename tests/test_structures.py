import pytest
from pack.structure import Stack


def test_stack():
    s = Stack()

    assert len(s) == 0
    assert not s

    s.push(1)
    s.push(2)
    s.push(3)

    assert len(s) == 3
    assert bool(s)
    assert s.peek() == 3
    assert len(s) == 3

    assert s.pop() == 3
    assert s.pop() == 2
    assert s.pop() == 1

    assert not s


def test_empty_pop():
    s = Stack()

    with pytest.raises(IndexError):
        s.pop()


def test_empty_peek():
    s = Stack()

    with pytest.raises(IndexError):
        s.peek()
