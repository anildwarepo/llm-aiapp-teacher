def test_ex1(my):
    assert my.ex1_is_teen(13) is True
    assert my.ex1_is_teen(19) is True
    assert my.ex1_is_teen(12) is False
    assert my.ex1_is_teen(20) is False


def test_ex2(my):
    assert [my.ex2_grade(n) for n in (95, 90, 80, 79)] == ["A", "A", "B", "C"]


def test_ex3(my):
    assert my.ex3_total([1, 2, 3]) == 6
    assert my.ex3_total([]) == 0


def test_ex4(my):
    assert my.ex4_count_long(["robot", "rocket", "a", "computer"]) == 2


def test_ex5(my):
    assert my.ex5_bot("Bye now") == "Goodbye!"
    assert my.ex5_bot("Why?") == "Good question!"
    assert my.ex5_bot("I like tea") == "Tell me more."


def test_ex6(my):
    assert my.ex6_days_to_goal(10, 3) == 4
    assert my.ex6_days_to_goal(0, 3) == 0
