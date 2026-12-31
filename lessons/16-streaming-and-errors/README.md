# Lesson 16: Streaming, Errors and Retries

**You will learn:** how to make an AI app feel fast, and how to keep it alive when the internet doesn't cooperate.

## Streaming

A long answer can take 20 seconds. Nobody likes to stare at an empty screen. With **streaming**, each piece shows up as soon as it's written:

```python
from aikit import stream

for piece in stream([{"role": "user", "content": "Tell me a story."}]):
    print(piece, end="", flush=True)
print()
```

- `end=""` stops `print` from starting a new line.
- `flush=True` shows it right away.

The total time is the same, but it *feels* much faster. You still have to put the pieces together if you want to save the answer.

A function that hands out values one at a time uses the word `yield` instead of `return`. It's called a **generator**.

## Things go wrong

| Error | Meaning | What to do |
|---|---|---|
| 400 | your request is wrong | fix your code. Trying again won't help |
| 401, 403 | wrong key or no permission | fix your settings |
| 429 | too many requests | wait, then try again |
| 500, 503 | the provider has a problem | wait, then try again |
| timeout | it took too long | try again |

## Waiting the right way

If a server is too busy and everybody tries again right away, it stays busy. So wait a little longer each time: 1 second, then 2, then 4. That's called **exponential backoff**.

```python
for attempt in range(4):
    print("wait", 2 ** attempt, "seconds")  # 1, 2, 4, 8
```

`2 ** 3` means 2 x 2 x 2. Always have a **limit**, or your program could try forever and cost real money.

The `openai` library already does this for you. In `aikit/config.py` we set `max_retries=3`. But you should know what it does, because you'll need the same trick for your own tools.

## Be kind to the user

Never show a raw error to the person using your app. Say what happened and what they can do: "The AI is busy right now. Please try again in a minute." Print the real error where only you can see it.

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_streaming.py
uv run python examples/02_retries.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 16](../../practice/PRACTICE.md#lesson-16).
