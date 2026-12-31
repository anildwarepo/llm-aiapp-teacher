import pytest


def broken(question):
    raise ConnectionError("no internet")


def test_ex1(my):
    assert my.ex1_safe_divide(6, 3) == 2
    assert my.ex1_safe_divide(6, 0) is None


def test_ex2(my):
    assert my.ex2_check_key("abc") == "abc"
    with pytest.raises(ValueError):
        my.ex2_check_key("")


def test_ex3(my):
    assert my.ex3_total_tokens(my.Reply("Hi", 10, 4)) == 14


def test_ex4(my):
    reply = my.ex4_make_reply("Hey")
    assert (reply.text, reply.output_tokens) == ("Hey", 5)


def test_ex5(my):
    assert my.ex5_ask_safely(str.upper, "hi") == "HI"
    assert my.ex5_ask_safely(broken, "hi") == "Sorry, try again later."


def test_ex6(my):
    tries = []

    def works_on_third(question):
        tries.append(question)
        if len(tries) < 3:
            raise ConnectionError
        return "finally"

    assert my.ex6_try_three_times(works_on_third, "hi") == "finally"
    assert my.ex6_try_three_times(broken, "hi") is None
