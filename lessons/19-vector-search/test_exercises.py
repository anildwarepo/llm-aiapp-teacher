import pytest

from aikit import embed


def test_ex1(my):
    store = []
    my.ex1_add(store, "hello", lambda texts: [[1, 2]])
    assert store == [{"text": "hello", "vector": [1, 2]}]


def test_ex2(my):
    store = [{"text": "a", "vector": [1, 0]}, {"text": "b", "vector": [0, 1]}]
    assert my.ex2_score_all(store, [2, 3]) == [(2, "a"), (3, "b")]


def test_ex3(my):
    assert my.ex3_top([(0.1, "a"), (0.9, "b"), (0.5, "c")], 2) == [(0.9, "b"), (0.5, "c")]


def test_ex4(my):
    texts = ["pizza on friday", "phones in lockers", "books for loan"]
    store = [{"text": t, "vector": embed([t])[0]} for t in texts]
    best = my.ex4_search(store, "when is pizza", 1, embed)
    assert best[0][1] == "pizza on friday"
    assert best[0][0] == pytest.approx(0.707, abs=0.01)


def test_ex5(my):
    assert my.ex5_only_good([(0.9, "a"), (0.2, "b")], 0.5) == ["a"]


def test_ex6(my):
    assert my.ex6_hybrid(["a", "b", "c"], ["b", "d", "c"]) == ["b", "a", "c", "d"]
