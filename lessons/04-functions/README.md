# Lesson 4: Functions

**You will learn:** how to give a piece of code a name, so you can use it again and again.

## Making a function

```python
def double(number):
    """Give back two times the number."""
    return number * 2

print(double(5))   # 10
print(double(21))  # 42
```

- `def` means "define". Then comes the name, and the inputs in brackets.
- The text in `"""triple quotes"""` says what it does. AI tools read this text too, as you'll see in Lesson 28!
- `return` gives the answer back and **ends** the function.

Making a function doesn't run it. You run it by **calling** it: its name, then brackets.

## Inputs with a default

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Ana"))                 # Hello, Ana!
print(greet("Ana", greeting="Hi"))  # Hi, Ana!
```

Writing `greeting="Hi"` names the input. AI functions have many settings, so you'll see this a lot.

## Functions that use functions

Big programs are small functions that call each other. If one is longer than your screen, split it.

A function is also a value, like a number. You can hand one function to another:

```python
def shout(text):
    return text.upper() + "!"

def use_twice(change, text):
    return change(change(text))

print(use_twice(shout, "hey"))  # HEY!!
```

Later you'll hand a function called `ask` to your own code. In a real app it asks an AI. In a test it's a fake one that costs nothing.

## Common mistakes

| You see | Fix |
|---|---|
| The answer is `None` | You forgot `return`. |
| `TypeError: missing 1 required positional argument` | You called it with too few inputs. |
| `<function double at 0x...>` | You forgot the brackets when calling it. |

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_functions.py
uv run python examples/02_prompt_maker.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 4](../../practice/PRACTICE.md#lesson-4).
