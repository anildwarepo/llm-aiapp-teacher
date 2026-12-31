# Hints for Lesson 29

**Exercise 1.** An empty list counts as False, so `not reply.tool_calls` is enough.

**Exercise 2.** `try`, `str(function(**args))`, `except Exception as error`.

**Exercise 3.** The order matters: first append `reply.message`, then the results.

**Exercise 4.** A `for` loop around exercise 3. After the loop, return "Out of steps".

**Exercise 5.** Check the length first. You can write `a == b == c`.
