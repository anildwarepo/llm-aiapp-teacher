# Hints for Lesson 17

**Exercise 1.** `len` and `>`.

**Exercise 2.** Make both sides small. Return `True` as soon as you find a word, and `False` after the loop.

**Exercise 3.** `re.sub(pattern, "[EMAIL]", text)`. In your code, write the pattern with single backslashes: `r"[\w.+-]+@[\w-]+\.\w+"`.

**Exercise 4.** Check first and return early. Then nest the calls: `ask(ex3_hide_emails(text))`.

**Exercise 5.** You can reuse exercise 2.

**Exercise 6.** Count the blocked ones, then compare with `>=`.
