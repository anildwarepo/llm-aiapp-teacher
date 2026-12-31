import pytest

from aikit import Reply, ToolCall


def script(*replies):
    """A pretend model that says these things, one after the other."""
    waiting = iter(replies)
    return lambda messages: next(waiting)


def wants(name, **args):
    return Reply(tool_calls=[ToolCall("c1", name, args)])


FUNCTIONS = {"double": lambda n: n * 2}


def test_ex1(my):
    assert my.ex1_is_done(Reply("Hi")) is True
    assert my.ex1_is_done(wants("double", n=2)) is False


def test_ex2(my):
    assert my.ex2_safe_run(FUNCTIONS["double"], {"n": 4}) == "8"
    assert my.ex2_safe_run(int, {}) == "0"
    assert my.ex2_safe_run(lambda n: 1 / n, {"n": 0}) == "Error: division by zero"


def test_ex3(my):
    messages = [{"role": "user", "content": "Double 4"}]
    reply = my.ex3_one_step(messages, FUNCTIONS, script(wants("double", n=4)))
    assert reply.tool_calls
    assert messages[1]["role"] == "assistant"
    assert messages[2] == {"role": "tool", "tool_call_id": "c1", "content": "8"}


def test_ex4(my):
    chat = script(wants("double", n=2), wants("double", n=4), Reply("It's 8"))
    assert my.ex4_agent("Double 2 twice", FUNCTIONS, chat) == "It's 8"
    assert my.ex4_agent("Loop!", FUNCTIONS, lambda m: wants("double", n=1), max_steps=3) == "Out of steps"


def test_ex5(my):
    a, b = ("search", {"q": "x"}), ("search", {"q": "y"})
    assert my.ex5_repeats([b, a, a, a]) is True
    assert my.ex5_repeats([a, a, b]) is False
    assert my.ex5_repeats([a, a]) is False
