import pytest


def test_ex1(my):
    assert my.ex1_cost(1_000_000, 2.0) == pytest.approx(2.0)
    assert my.ex1_cost(500, 2.0) == pytest.approx(0.001)


def test_ex2(my):
    assert my.ex2_call_cost(2000, 500, 0.10, 0.50) == pytest.approx(0.00045)


def test_ex3(my):
    assert my.ex3_monthly(0.001, users=100, calls_per_day=5) == pytest.approx(15)


def test_ex4(my):
    assert my.ex4_cheapest({"big": 10, "small": 0.1, "medium": 2}) == "small"


def test_ex5(my):
    assert my.ex5_calls_for_budget(5, 0.3) == 16


def test_ex6(my):
    calls = []

    def ask(question):
        calls.append(question)
        return question.upper()

    saved = {}
    assert my.ex6_cached_ask(ask, "hi", saved) == "HI"
    assert my.ex6_cached_ask(ask, "hi", saved) == "HI"
    assert calls == ["hi"], "The second time, use the saved answer"
