# Hints for Lesson 22

**Exercise 1.** The README has almost the same function.

**Exercise 2.** `stored.get(name)` gives `None` for a new file. `None` is never equal to a fingerprint.

**Exercise 3.** Loop over `stored` and check `not in files`. Then `sorted`.

**Exercise 4.** `range(new_count, old_count)` is empty if the file grew.

**Exercise 5.** Two loops: one over the files, and one over the names from exercise 3. `del stored[name]` removes a key.
