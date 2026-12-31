# Hints for Lesson 34

**Exercise 1.** The order of the `if`s is the order in the task.

**Exercise 2.** `plan.get(part)` is `None` if it's missing and `""` if it's empty. `not` is True for both.

**Exercise 3.** First make a list of the good ones. Then use `min(good, key=lambda model: model["price"])`.

**Exercise 4.** Loop over the pairs and return inside the `if`. The default comes after the loop.

**Exercise 5.** Store the answer in a variable, so you don't call the function twice.
