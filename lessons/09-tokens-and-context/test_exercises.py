def message(letters):
    return {"role": "user", "content": "a" * letters}


CHAT = [message(40), message(80), message(120), message(40)]  # 10, 20, 30 and 10 tokens


def test_ex1(my):
    assert my.ex1_guess_tokens("a" * 40) == 10
    assert my.ex1_guess_tokens("a") == 1


def test_ex2(my):
    assert my.ex2_total(CHAT) == 70


def test_ex3(my):
    assert my.ex3_fits(CHAT, window=100, answer_space=30) is True
    assert my.ex3_fits(CHAT, window=100, answer_space=31) is False


def test_ex4(my):
    assert my.ex4_last_messages(CHAT, 2) == [CHAT[0], CHAT[2], CHAT[3]]
    assert my.ex4_last_messages(CHAT, 5) == CHAT


def test_ex5(my):
    assert my.ex5_trim(CHAT, 100) == CHAT
    assert my.ex5_trim(CHAT, 50) == [CHAT[0], CHAT[2], CHAT[3]]
    assert my.ex5_trim(CHAT, 5) == [CHAT[0], CHAT[3]]
    assert len(CHAT) == 4, "Don't change the list you were given. Make a copy."
