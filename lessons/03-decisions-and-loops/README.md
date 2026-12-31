# Lesson 3: Decisions and Loops

**You will learn:** how a program chooses what to do, and how to repeat things.

## if, elif, else

```python
score = 85
if score >= 90:
    print("Wow!")
elif score >= 70:
    print("Good job")
else:
    print("Keep going")
```

- The line ends with a colon `:`.
- The lines that belong to it are moved in by **4 spaces**. That's how Python knows what's inside.
- Python picks the first one that's true and skips the rest.

| Write | Means |
|---|---|
| `==` `!=` | equal, not equal |
| `<` `<=` `>` `>=` | smaller, bigger |
| `and` `or` `not` | combine them |

One `=` stores. Two `==` compare!

## for: repeat for each thing

```python
for color in ["red", "green", "blue"]:
    print(color)

for number in range(3):
    print(number)  # 0, 1, 2
```

## while: repeat as long as something is true

```python
count = 3
while count > 0:
    print(count)
    count = count - 1
print("Go!")
```

`break` leaves the loop right away. A chatbot is really just a `while True:` loop: read a message, answer it, repeat, until the user types `quit`.

## Adding things up in a loop

Start with an empty result, and add to it each time around:

```python
total = 0
for price in [3, 5, 2]:
    total = total + price
print(total)  # 10
```

## Common mistakes

| You see | Fix |
|---|---|
| `SyntaxError: expected ':'` | Add the colon at the end of `if`, `for`, `while` or `else`. |
| `SyntaxError: invalid syntax. Maybe you meant '=='` | Use `==` to compare. |
| The program never stops | Press Ctrl + C. Something in your `while` has to change. |

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_loops.py
uv run python examples/02_rule_bot.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 3](../../practice/PRACTICE.md#lesson-3).
