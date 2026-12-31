import pytest


def test_ex1(my):
    assert my.ex1_join(["Hel", "lo ", "you"]) == "Hello you"


def test_ex2(my):
    assert [my.ex2_should_retry(c) for c in (400, 401, 429, 500, 503)] == [False, False, True, True, True]


def test_ex3(my):
    assert my.ex3_waits(4) == [1, 2, 4, 8]


def test_ex4(my):
    assert "wait" in my.ex4_kind_message(429)
    assert "break" in my.ex4_kind_message(503)
    assert "adult" in my.ex4_kind_message(400)


def test_ex5(my):
    words = my.ex5_words("one two three")
    assert not isinstance(words, (list, str)), "Use yield, not return"
    assert list(words) == ["one", "two", "three"]


def test_ex6(my):
    waits = []
    results = iter([None, None, "yes!"])

    def shaky(question):
        answer = next(results)
        if answer is None:
            raise ConnectionError
        return answer

    assert my.ex6_retry(shaky, "hi", waits.append) == "yes!"
    assert waits == [1, 2]

    def broken(question):
        raise ConnectionError

    waits.clear()
    with pytest.raises(ConnectionError):
        my.ex6_retry(broken, "hi", waits.append)
    assert waits == [1, 2]
