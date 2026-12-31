def test_ex1(my):
    assert my.ex1_area(3, 4) == 12


def test_ex2(my):
    assert my.ex2_clean("  Hello OTTER ") == "hello otter"


def test_ex3(my):
    assert my.ex3_mentions_ai("I built a Robot!") is True
    assert my.ex3_mentions_ai("I built a boat") is False


def test_ex4(my):
    assert my.ex4_minutes(125) == "2 min 5 s"
    assert my.ex4_minutes(59) == "0 min 59 s"


def test_ex5(my):
    assert my.ex5_guess_tokens("a" * 40) == 10
    assert my.ex5_guess_tokens("a" * 43) == 11


def test_ex6(my):
    assert my.ex6_shorten("artificial intelligence") == "artificial..."
