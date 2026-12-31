# LESSON 14 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_prompt(task, reader, format):
    """Exercise 1: Give back three lines:
    Task: ...
    Reader: ...
    Format: ..."""
    return f"Task: {task}\nReader: {reader}\nFormat: {format}"


def ex2_wrap(text):
    """Exercise 2: Put <text> on the line before the text and </text> on the line after."""
    return f"<text>\n{text}\n</text>"


def ex3_few_shot(examples, message):
    """Exercise 3: examples is a list of pairs: (message, topic). For each pair write
    Message: ...
    Topic: ...
    and at the end write the new message with an empty "Topic:".
    Put all lines together with a newline between them."""
    lines = []
    for text, topic in examples:
        lines.append(f"Message: {text}")
        lines.append(f"Topic: {topic}")
    lines.append(f"Message: {message}")
    lines.append("Topic:")
    return "\n".join(lines)


def ex4_step_by_step(problem):
    """Exercise 4: Give back the problem, a newline, and then:
    Think step by step. Then write the result on the last line as "Answer: ..."."""
    return problem + '\nThink step by step. Then write the result on the last line as "Answer: ...".'


def ex5_find_answer(text):
    """Exercise 5: Find the last line that starts with "Answer:" and give back
    what comes after it, without spaces at the ends. Give back None if there's none."""
    for line in reversed(text.splitlines()):
        if line.startswith("Answer:"):
            return line.replace("Answer:", "").strip()
    return None


def ex6_vote(ask, question):
    """Exercise 6 (challenge): Models can give different answers each time. Ask 5 times,
    and give back the answer that came up most often."""
    answers = [ask(question) for _ in range(5)]
    return max(answers, key=answers.count)
