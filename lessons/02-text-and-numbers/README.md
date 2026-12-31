# Lesson 2: Text and Numbers

**You will learn:** the basic kinds of values, how to change them, and how to ask the user something.

## Four kinds of values

| Kind | Name in Python | Example |
|---|---|---|
| Whole number | `int` | `42` |
| Decimal number | `float` | `3.5` |
| Text | `str` | `"hello"` |
| Yes or no | `bool` | `True`, `False` |

`type(x)` tells you what kind something is.

## Math

```python
print(7 + 2, 7 - 2, 7 * 2)  # 9 5 14
print(7 / 2)   # 3.5  normal division
print(7 // 2)  # 3    how many whole times it fits
print(7 % 2)   # 1    what is left over
print(round(3.14159, 2))  # 3.14
```

## Working with text

```python
text = "  Hello Otter  "
print(text.strip())           # Hello Otter   (no spaces at the ends)
print(text.lower())           # all small letters
print("a,b,c".split(","))     # ['a', 'b', 'c']
print("cat" in "concatenate") # True
print(len("otter"))           # 5
print("I like cats".replace("cats", "otters"))
```

The dot means "use a tool that belongs to this value". Strings never change: these tools give you a **new** string.

You can take a piece of text with **slicing**. Counting starts at 0:

```python
word = "otter"
print(word[0])    # o
print(word[:3])   # ott   the first 3 letters
```

## Changing the kind

`"5"` is text and `5` is a number. `int("5")`, `float("2.5")` and `str(5)` change one into the other.

## Asking the user

`input` shows a question and waits. It **always** gives you text, so use `int(...)` when you need a number.

```text
age = int(input("How old are you? "))
```

## Common mistakes

| You see | Fix |
|---|---|
| `TypeError: can only concatenate str` | You mixed text and a number. Use an f-string. |
| `ValueError: invalid literal for int()` | The text isn't a whole number. |
| The text didn't change | Store the new text: `text = text.lower()`. |

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_text_tools.py
uv run python examples/02_ask_the_user.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 2](../../practice/PRACTICE.md#lesson-2).
