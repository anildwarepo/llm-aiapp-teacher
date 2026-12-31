# Hints for Lesson 15

**Exercise 1.** `try`, `except json.JSONDecodeError`, like in Lesson 7.

**Exercise 2.** Build `properties` in a loop: every key gets `{"type": "string"}`.

**Exercise 3.** `if key not in data`.

**Exercise 4.** `text.find("{")` gives the first position, and `text.rfind("}")` the last one. A slice stops *before* its end, so add 1.

**Exercise 5.** Use your answers to exercises 1 and 3 inside a `for _ in range(3):` loop.
