from aikit import chat

CHAT = [
    {"role": "system", "content": "Be nice."},
    {"role": "user", "content": "Hi"},
    {"role": "assistant", "content": "Hello!"},
    {"role": "user", "content": "Bye"},
]


def test_ex1(my):
    assert my.ex1_start("Be nice.") == [{"role": "system", "content": "Be nice."}]


def test_ex2(my):
    expected = "You are a math coach. Use at most 3 sentences. If you don't know, say so."
    assert my.ex2_system_message("a math coach", 3) == expected


def test_ex3(my):
    messages = []
    my.ex3_turn(messages, "My name is Zoe.", chat)
    answer = my.ex3_turn(messages, "What is my name?", chat)
    assert "Zoe" in answer
    assert [m["role"] for m in messages] == ["user", "assistant", "user", "assistant"]


def test_ex4(my):
    assert my.ex4_count_roles(CHAT) == {"system": 1, "user": 2, "assistant": 1}


def test_ex5(my):
    assert my.ex5_transcript(CHAT) == "You: Hi\nAI: Hello!\nYou: Bye"
