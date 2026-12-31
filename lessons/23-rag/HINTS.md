# Hints for Lesson 23

**Exercise 1.** An f-string. The outside brackets are just text.

**Exercise 2.** `"\n\n".join(...)` puts an empty line between the sources.

**Exercise 3.** Check `not hits` first. If the list is empty, `hits[0]` would crash.

**Exercise 4.** Append a name only if it isn't in your list yet.

**Exercise 5.** `answer.split("[")[1:]` gives everything after each `[`. For each part, the name is `part.split("]")[0]`.
