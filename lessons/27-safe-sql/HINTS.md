# Hints for Lesson 27

**Exercise 1.** `strip`, then `upper`, then `startswith`. Join two checks with `or`.

**Exercise 2.** `sqlite3.connect(f"file:{path}?mode=ro", uri=True)`.

**Exercise 3.** `return run(sql), None` gives back two things at once. In the `except` part, use `str(error)`.

**Exercise 4.** An f-string with three `\n`.

**Exercise 5.** Keep a variable called `prompt`. It starts as the question. After a failure, it becomes the text from exercise 4.
