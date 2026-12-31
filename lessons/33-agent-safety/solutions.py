# LESSON 33 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

from pathlib import Path


def ex1_needs_ok(name):
    """Exercise 1: True if the tool's name starts with send_, delete_ or buy_"""
    return name.startswith("send_") or name.startswith("delete_") or name.startswith("buy_")


def ex2_too_dangerous(reads_strangers, sees_private, can_send):
    """Exercise 2: The rule "never all three". Each input is True or False.
    True if all three are True."""
    return reads_strangers and sees_private and can_send


def ex3_run_with_ok(name, action, approve):
    """Exercise 3: If the tool needs an OK (exercise 1) and approve(name) is not True, give back
    "Stopped". Otherwise give back action()."""
    if ex1_needs_ok(name) and not approve(name):
        return "Stopped"
    return action()


def ex4_read_fenced(folder, name):
    """Exercise 4: Read a text file, but only from inside the folder. If the real path is
    outside, or the file doesn't exist, give back "Not allowed"."""
    folder = Path(folder).resolve()
    file = (folder / name).resolve()
    if not file.is_relative_to(folder) or not file.is_file():
        return "Not allowed"
    return file.read_text(encoding="utf-8")


def ex5_budget(costs, limit):
    """Exercise 5 (challenge): costs is a list with the price of each step. The agent must stop
    BEFORE a step that would go over the limit. Give back how many steps it can do."""
    spent = 0
    steps = 0
    for cost in costs:
        if spent + cost > limit:
            break
        spent += cost
        steps += 1
    return steps
