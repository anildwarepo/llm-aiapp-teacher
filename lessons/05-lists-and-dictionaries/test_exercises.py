CHAT = [
    {"role": "user", "content": "Hi"},
    {"role": "assistant", "content": "Hello!"},
    {"role": "user", "content": "Bye"},
]


def test_ex1(my):
    assert my.ex1_first_and_last([1, 2, 3]) == [1, 3]


def test_ex2(my):
    assert my.ex2_club_of({"name": "Ana", "club": "Art"}) == "Art"
    assert my.ex2_club_of({"name": "Ben"}) == "none"


def test_ex3(my):
    assert my.ex3_user_message("Hi") == {"role": "user", "content": "Hi"}


def test_ex4(my):
    assert my.ex4_last_text(CHAT) == "Bye"


def test_ex5(my):
    assert my.ex5_user_texts(CHAT) == ["Hi", "Bye"]


def test_ex6(my):
    assert my.ex6_count_words("The cat saw the dog") == {"the": 2, "cat": 1, "saw": 1, "dog": 1}
