def test_ex1(my):
    assert my.ex1_too_long("hello", 4) is True
    assert my.ex1_too_long("hello", 5) is False


def test_ex2(my):
    assert my.ex2_blocked("How do I HACK this?", ["hack"]) is True
    assert my.ex2_blocked("How do I bake this?", ["hack"]) is False


def test_ex3(my):
    assert my.ex3_hide_emails("Write to ana.p@example.com please") == "Write to [EMAIL] please"
    assert my.ex3_hide_emails("a@b.com and c@d.org") == "[EMAIL] and [EMAIL]"


def test_ex4(my):
    seen = []

    def ask(text):
        seen.append(text)
        return "ok"

    assert my.ex4_guard(ask, "hack the school", ["hack"]) == "I can't help with that."
    assert seen == [], "A blocked text must not reach the model"
    assert my.ex4_guard(ask, "I am a@b.com", ["hack"]) == "ok"
    assert seen == ["I am [EMAIL]"]


def test_ex5(my):
    assert my.ex5_check_answer("The code is 4711", ["4711"]) == "[removed]"
    assert my.ex5_check_answer("Hello", ["4711"]) == "Hello"


def test_ex6(my):
    texts = ["hi", "hack it", "please hack"]
    assert my.ex6_count_strikes(texts, ["hack"], 2) is True
    assert my.ex6_count_strikes(texts, ["hack"], 3) is False
