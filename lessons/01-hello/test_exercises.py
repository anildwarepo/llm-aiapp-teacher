def test_ex1(my):
    assert my.ex1_hello() == "Hello, AI!"


def test_ex2(my):
    assert my.ex2_favorite() == 7


def test_ex3(my):
    assert my.ex3_greet("Ana") == "Hi, Ana!"
    assert my.ex3_greet("Zed") == "Hi, Zed!"


def test_ex4(my):
    assert my.ex4_next_year("Ben", 13) == "Ben will be 14"


def test_ex5(my):
    assert my.ex5_prompt("volcanoes") == "Explain volcanoes to a beginner."
