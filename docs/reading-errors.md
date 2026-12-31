# Reading Error Messages

An error isn't Python being angry. It's Python telling you where to look.

## Read it from the bottom

```text
Traceback (most recent call last):
  File "chat.py", line 8, in <module>
    print(last_text(messages))
  File "chat.py", line 4, in last_text
    return messages[-1]["text"]
KeyError: 'text'
```

1. **The last line** says what happened: there's no key called `text`.
2. **The lines above it** say where: line 4 in `chat.py`.
3. **Further up** is how the program got there: line 8 called `last_text`.

So: open line 4, and check what the key is really called. (It's `content`.)

If the error is long, look for the last line that names **your** file. The rest is inside libraries.

## The most common errors

| Error | Usually means |
|---|---|
| `SyntaxError` | A missing quote, bracket or colon. Look at the line above, too. |
| `IndentationError` | Wrong number of spaces at the start of a line. |
| `NameError` | A typo, or you use a variable before you made it. |
| `TypeError` | Wrong kind of value, like text + number. Or the wrong number of inputs. |
| `ValueError` | Right kind, but it makes no sense: `int("ten")`. |
| `KeyError` | The dictionary doesn't have that key. |
| `IndexError` | The list is too short. |
| `AttributeError` | That object doesn't have that part. If it says `NoneType`, a function forgot to `return`. |
| `FileNotFoundError` | Wrong folder or wrong name. |
| `ModuleNotFoundError` | Start your program with `uv run python`. |

## When a test fails

```text
    assert my.ex1_area(3, 4) == 12
E   assert 7 == 12
E    +  where 7 = ex1_area(3, 4)
```

- The test called your function with 3 and 4.
- Your function gave back **7**, but the right answer is **12**.
- You added instead of multiplying!

If it says `None == 12`, your function has no `return`.

## Errors from AI providers

They have a number:

| Number | Means | Do |
|---|---|---|
| 400 | something in the request is wrong | read the message, it names the problem |
| 401 | who are you? | check your key, or run `az login` |
| 403 | you're not allowed to | ask the owner of the account |
| 404 | not found | check the model name and the address |
| 429 | too fast, or no money left | wait, or check the account |
| 500 and up | the provider has a problem | wait and try again |

Lesson 16 shows how your program can deal with these by itself.
