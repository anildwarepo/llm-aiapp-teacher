TESTS = [
    {"question": "When is art?", "source": "clubs", "must_have": "Monday"},
    {"question": "When is pizza?", "source": "lunch", "must_have": "Friday"},
    {"question": "Who is king?", "source": "none", "must_have": "don't know"},
]
OLD = {"When is art?": "On MONDAY.", "When is pizza?": "Maybe Tuesday", "Who is king?": "Elvis"}
NEW = {"When is art?": "On Sunday.", "When is pizza?": "On Friday", "Who is king?": "I don't know."}


def test_ex1(my):
    assert my.ex1_has_fact("It's on MONDAY.", "Monday") is True
    assert my.ex1_has_fact("It's on Tuesday.", "Monday") is False


def test_ex2(my):
    assert my.ex2_score([True, False, True]) == 67
    assert my.ex2_score([False]) == 0


def test_ex3(my):
    assert my.ex3_hit_rate(TESTS[:2], lambda q: ["clubs", "sports"]) == 50


def test_ex4(my):
    assert my.ex4_failures(TESTS, OLD.get) == ["When is pizza?", "Who is king?"]


def test_ex5(my):
    assert my.ex5_better(TESTS, OLD.get, NEW.get) == "new"
    assert my.ex5_better(TESTS, NEW.get, OLD.get) == "old"
    assert my.ex5_better(TESTS, OLD.get, OLD.get) == "same"


def test_ex6(my):
    assert my.ex6_broken_by_change(TESTS, OLD.get, NEW.get) == ["When is art?"]
