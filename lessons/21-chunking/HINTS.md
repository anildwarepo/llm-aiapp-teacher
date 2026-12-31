# Hints for Lesson 21

**Exercise 1.** `range(0, len(text), size)` counts in steps of `size`. Slice from each step.

**Exercise 2.** `text.split("\n\n")`, then `strip`. An empty text counts as False in an `if`.

**Exercise 3.** Each new chunk starts `size - overlap` words after the last one. Stop when `start + size` reaches the end of the list.

**Exercise 4.** One f-string with `\n`.

**Exercise 5.** Go through the lines and remember the current heading. Start with `heading = None`, so that you can skip the first lines.
