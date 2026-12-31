TEXT = "the cat eats fish and the cat sleeps while the dog runs"


def test_ex1(my):
    assert my.ex1_followers(["a", "b", "a", "c"], "a") == ["b", "c"]
    assert my.ex1_followers(["a", "b"], "b") == []


def test_ex2(my):
    assert my.ex2_most_common(["x", "y", "y"]) == "y"


def test_ex3(my):
    assert my.ex3_chance(["fish", "ham", "ham", "ham"], "fish") == 0.25


def test_ex4(my):
    assert my.ex4_predict(TEXT, "the") == "cat"
    assert my.ex4_predict(TEXT, "runs") is None


def test_ex5(my):
    assert my.ex5_write(TEXT, "while", 2) == "while the cat"
    assert my.ex5_write(TEXT, "dog", 5) == "dog runs"
