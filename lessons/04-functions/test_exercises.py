def test_ex1(my):
    assert my.ex1_triple(4) == 12


def test_ex2(my):
    assert my.ex2_introduce("Ana") == "Ana is a student"
    assert my.ex2_introduce("Ana", role="coder") == "Ana is a coder"


def test_ex3(my):
    assert my.ex3_biggest(2, 9) == 9
    assert my.ex3_biggest(9, 2) == 9
    assert my.ex3_biggest(5, 5) == 5


def test_ex4(my):
    assert my.ex4_make_prompt("Why?") == "Answer in at most 50 words: Why?"
    assert my.ex4_make_prompt("Why?", words=5) == "Answer in at most 5 words: Why?"


def test_ex5(my):
    assert my.ex5_ask_politely(str.upper, "help") == "PLEASE: HELP"


def test_ex6(my):
    assert my.ex6_try_all(len, ["a", "abc"]) == [1, 3]
