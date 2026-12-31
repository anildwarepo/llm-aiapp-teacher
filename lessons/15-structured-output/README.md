# Lesson 15: Structured Output

**You will learn:** how to get JSON from a model, so that your program can use the answer.

## Why?

People can read "The art show is on Friday in the gym!". A program can't easily find the day in there. But it can use this:

```json
{"event": "art show", "day": "Friday", "place": "gym"}
```

Structured output turns messy text into data. It's also how function calling works (Lesson 28).

## Way 1: just ask

"Answer only with JSON that has the keys event, day and place." This often works. But sometimes the model adds "Sure! Here is your JSON:", and your program crashes.

## Way 2: give a schema

A **JSON schema** describes the shape you want. The provider makes sure that the answer fits:

```python
schema = {
    "type": "object",
    "properties": {
        "day": {"type": "string", "description": "The day of the week"},
        "tickets": {"type": "integer"},
        "mood": {"type": "string", "enum": ["happy", "sad", "neutral"]},
    },
    "required": ["day", "tickets", "mood"],
    "additionalProperties": False,
}
```

- `properties` are the keys, each with a `type`: `string`, `integer`, `number`, `boolean`, `array` or `object`.
- `enum` means "one of these, nothing else".
- `description` helps the model understand what you want.
- `required` and `additionalProperties: False` mean "all of these, and no others".

Then call `chat(messages, schema=schema)` and read the text with `json.loads`.

## Always check

The schema guarantees the **shape**, not the **truth**. A model can put the wrong day into a perfect JSON. And some providers don't support schemas. So check:

1. Can it be read as JSON?
2. Are all the keys there?
3. Do the values make sense?

If not, ask again and tell the model what was wrong.

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_text_to_data.py
uv run python examples/02_sort_messages.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 15](../../practice/PRACTICE.md#lesson-15).
