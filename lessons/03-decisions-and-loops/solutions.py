# LESSON 3 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_is_teen(age):
    """Exercise 1: True if the age is from 13 to 19."""
    return age >= 13 and age <= 19


def ex2_grade(score):
    """Exercise 2: 90 or more is "A", 80 or more is "B", anything lower is "C"."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    else:
        return "C"


def ex3_total(numbers):
    """Exercise 3: Add up all the numbers with a loop."""
    total = 0
    for number in numbers:
        total = total + number
    return total


def ex4_count_long(words):
    """Exercise 4: How many words have more than 5 letters?"""
    count = 0
    for word in words:
        if len(word) > 5:
            count = count + 1
    return count


def ex5_bot(message):
    """Exercise 5: If the message contains "bye", answer "Goodbye!".
    If it ends with a question mark, answer "Good question!".
    Otherwise answer "Tell me more."."""
    if "bye" in message.lower():
        return "Goodbye!"
    elif message.endswith("?"):
        return "Good question!"
    return "Tell me more."


def ex6_days_to_goal(goal, per_day):
    """Exercise 6 (challenge): You save per_day dollars each day.
    How many days until you have at least goal dollars? Use while."""
    days = 0
    saved = 0
    while saved < goal:
        saved = saved + per_day
        days = days + 1
    return days
