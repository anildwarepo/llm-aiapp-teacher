import pytest

from aikit import embed


def test_ex1(my):
    assert my.ex1_dot([1, 2], [3, 4]) == 11


def test_ex2(my):
    assert my.ex2_length([3, 4]) == pytest.approx(5)


def test_ex3(my):
    assert my.ex3_similarity([1, 2], [2, 4]) == pytest.approx(1)
    assert my.ex3_similarity([1, 0], [0, 1]) == pytest.approx(0)


def test_ex4(my):
    animals = {"cat": [1, 0.9], "whale": [0, 1], "rock": [-1, 0]}
    assert my.ex4_closest([1, 1], animals) == "cat"


def test_ex5(my):
    assert my.ex5_same_meaning(embed, "robot club", "the robot clubs", 0.9) is True
    assert my.ex5_same_meaning(embed, "robot club", "pizza lunch", 0.5) is False
