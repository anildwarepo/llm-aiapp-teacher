# Hints for Lesson 14

**Exercise 1.** `\n` starts a new line inside a string.

**Exercise 2.** An f-string with two `\n`.

**Exercise 3.** Collect the lines in a list. You can unpack pairs in the loop: `for text, topic in examples:`. Join with `"\n".join(...)`.

**Exercise 4.** The text has double quotes in it, so put single quotes around it.

**Exercise 5.** `reversed(text.splitlines())` goes through the lines from the end.

**Exercise 6.** Put five answers in a list. `max(answers, key=answers.count)` finds the most common one.
