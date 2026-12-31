CHANCES = {"cat": 0.25, "dog": 0.5, "fish": 0.125, "dragon": 0.125}


def test_ex1(my):
    assert my.ex1_settings_for("facts") == {"temperature": 0}
    assert my.ex1_settings_for("story") == {"temperature": 0.9}
    assert my.ex1_settings_for("email") == {"temperature": 0.5}


def test_ex2(my):
    assert my.ex2_was_cut("length") is True
    assert my.ex2_was_cut("stop") is False


def test_ex3(my):
    assert my.ex3_most_likely(CHANCES) == "dog"


def test_ex4(my):
    assert my.ex4_apply_stop("one\ntwo", "\n") == "one"
    assert my.ex4_apply_stop("one", "\n") == "one"


def test_ex5(my):
    assert my.ex5_top_p(CHANCES, 0.4) == ["dog"]
    assert my.ex5_top_p(CHANCES, 0.75) == ["dog", "cat"]
    assert len(my.ex5_top_p(CHANCES, 1)) == 4
