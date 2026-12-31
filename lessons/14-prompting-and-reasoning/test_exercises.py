def test_ex1(my):
    assert my.ex1_prompt("Write a quiz", "grade 8", "3 questions") == (
        "Task: Write a quiz\nReader: grade 8\nFormat: 3 questions"
    )


def test_ex2(my):
    assert my.ex2_wrap("Hi there") == "<text>\nHi there\n</text>"


def test_ex3(my):
    result = my.ex3_few_shot([("When is soccer?", "sports")], "Is there pizza?")
    assert result == "Message: When is soccer?\nTopic: sports\nMessage: Is there pizza?\nTopic:"


def test_ex4(my):
    assert my.ex4_step_by_step("2 + 2?") == (
        '2 + 2?\nThink step by step. Then write the result on the last line as "Answer: ...".'
    )


def test_ex5(my):
    assert my.ex5_find_answer("Step 1: 3 x 4 = 12\nAnswer: 7 ") == "7"
    assert my.ex5_find_answer("Answer: 3\nWait, no.\nAnswer: 4") == "4"
    assert my.ex5_find_answer("I don't know") is None


def test_ex6(my):
    answers = iter(["7", "8", "7", "7", "9"])
    assert my.ex6_vote(lambda question: next(answers), "How many?") == "7"
