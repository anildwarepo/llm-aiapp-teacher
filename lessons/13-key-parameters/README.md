# Lesson 13: Key Parameters

**You will learn:** the settings that change how a model answers.

## The settings

| Setting | What it does | Try |
|---|---|---|
| `temperature` | how adventurous the word choice is | 0 for facts, 0.8 for stories |
| `top_p` | only look at the most likely words | leave it alone if you use temperature |
| `max_tokens` | the longest answer allowed | always set one, to control cost |
| `stop` | end when this text appears | `["\n"]` for one line |
| `reasoning_effort` | how long the model thinks first | `"low"` for easy, `"high"` for hard |

```python
from aikit import ask

print(ask("Name an otter.", temperature=1.0, max_tokens=300))
```

## Temperature

The model gives every possible next token a chance (Lesson 8). Temperature changes those chances:

- **Low (0 to 0.3):** the favorite almost always wins. Answers are steady. Good for facts, SQL and code.
- **High (0.8 and up):** unusual words get a real chance. Good for stories and ideas.

Even at 0, you may not get exactly the same answer twice.

## max_tokens cuts, it doesn't shorten

The model doesn't plan for the limit. It just gets cut off in the middle of a... See? If you want a short answer, **ask** for one. Use the limit as a safety net. `reply.finish_reason` tells you what happened: `stop` means finished, and `length` means cut off.

Models that think first use up part of the limit for thinking. If it's too small, you can get an empty answer.

## Not every model has every setting

Models that think first often don't accept `temperature` or `top_p`. They have `reasoning_effort` instead. In 2026, that's most of the big ones! If your model refuses a setting, `aikit` leaves it out and prints a note.

That's why example 1 *builds* temperature: you can see the idea with any model, even offline.

## Common mistakes

| You see | Fix |
|---|---|
| The answer stops in the middle | Raise `max_tokens`. |
| The answer is empty | The model used all the tokens for thinking. Raise `max_tokens`. |
| `Unsupported parameter` or a 400 error | This model doesn't have that setting. Leave it out. |

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_temperature.py
uv run python examples/02_settings.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 13](../../practice/PRACTICE.md#lesson-13).
