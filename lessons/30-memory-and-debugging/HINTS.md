# Hints for Lesson 30

**Exercise 1.** Three slices, with commas between them after `return`.

**Exercise 2.** Unpack exercise 1: `first, old, new = ...`. Then build a list and add `new` with `+`.

**Exercise 3.** `with open(path, "a", encoding="utf-8") as file:` and `file.write(...)`. Don't forget `"\n"`.

**Exercise 4.** Check `Path(path).exists()` first. `splitlines()` gives the list.

**Exercise 5.** `json.loads(line)` for each line, then add two numbers.

**Exercise 6.** A loop inside a loop, and the counting trick.
