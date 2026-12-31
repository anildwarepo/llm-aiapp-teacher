def test_ex1(my):
    assert my.ex1_choose(True, True, True) == "code"
    assert my.ex1_choose(False, True, True) == "sql"
    assert my.ex1_choose(False, True, False) == "rag"
    assert my.ex1_choose(False, False, False) == "prompt"


def test_ex2(my):
    plan = {"who": "my class", "input": "a question", "output": "", "data": "clubs", "cost": "1 dollar"}
    assert my.ex2_missing_plan(plan) == ["output", "test"]


def test_ex3(my):
    models = [
        {"name": "tiny", "score": 60, "price": 1},
        {"name": "medium", "score": 85, "price": 5},
        {"name": "huge", "score": 95, "price": 50},
    ]
    assert my.ex3_cheapest_good(models, 80) == "medium"
    assert my.ex3_cheapest_good(models, 99) is None


def test_ex4(my):
    ways = [("how many", lambda q: "sql"), ("rule", lambda q: "rag")]
    assert my.ex4_route("How many rules?", ways, lambda q: "chat") == "sql"
    assert my.ex4_route("Which RULE is best?", ways, lambda q: "chat") == "rag"
    assert my.ex4_route("Hello", ways, lambda q: "chat") == "chat"


def test_ex5(my):
    called = []

    def way(name):
        return lambda question: called.append(name) or name

    result = my.ex5_try_in_order("Hi", [way("small"), way("medium"), way("big")], lambda a: a != "small")
    assert result == "medium"
    assert called == ["small", "medium"], "Don't pay for the big one if you don't need it"
    assert my.ex5_try_in_order("Hi", [way("small")], lambda a: False) is None
