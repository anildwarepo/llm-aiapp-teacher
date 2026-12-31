# Lesson 1: Hello, Python!

**You will learn:** how to run a program, print text, and store things in variables.

## What is a program?

A program is a list of instructions. Python reads them from top to bottom and does them one at a time. You write them in a file that ends in `.py`.

```python
print("Hello, world!")
```

- `print` shows something on the screen.
- The text goes in quotes. Text in quotes is called a **string**.
- The round brackets hold what you give to `print`.

## Variables

A **variable** is a name for a value. The `=` means "store this under that name".

```python
name = "Ana"
age = 13
print(name)
print(age)
```

Names use small letters and `_`, like `best_score`. No quotes around numbers!

## Putting values into text

Write an `f` before the quotes, and use curly brackets for the values. This is an **f-string**. You will use it in every AI app, because messages to an AI are just text.

```python
name = "Ana"
print(f"Hello, {name}! Next year you turn {13 + 1}.")
```

## Comments

Python skips everything after a `#`. Comments are notes for people.

```python
# This line does nothing
print("This line works")
```

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_hello.py
uv run python examples/02_variables.py
```

## How the exercises work

Each exercise is a **function**: a box of code with a name. You'll learn to make your own in Lesson 4. For now, just write your answer after the word `return`, with 4 spaces in front:

```python
def ex0_example():
    """Exercise 0: Give back the word cat."""
    return "cat"
```

`return` hands the answer back. (`print` only shows it on the screen, so the tests can't see it.)

## Common mistakes

| You see | Fix |
|---|---|
| `SyntaxError: unterminated string literal` | You forgot a closing quote. |
| `NameError: name 'nmae' is not defined` | A typo in a name, or text without quotes. |
| `IndentationError` | The spaces at the start of the line are wrong. Use 4. |

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 1](../../practice/PRACTICE.md#lesson-1).
