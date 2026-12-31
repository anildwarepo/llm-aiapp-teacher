# Lesson 30: Memory and Debugging

**You will learn:** how to help an app remember things, and how to find out what went wrong.

## Two kinds of memory

| | Short-term | Long-term |
|---|---|---|
| What | this conversation | facts for next week |
| Where | the list of messages | a file or a database |
| Problem | it gets too long | what is worth saving? |

## Shrink the past

In Lesson 9 you dropped old messages. A gentler way is to **summarize** them:

```text
[system rules]                         [system rules]
[20 old messages]        ->            [a short summary of the 20]
[4 newest messages]                    [4 newest messages]
```

The model writes the summary for you. Some details get lost, so keep the newest messages word for word.

## Save facts

Give your agent two tools: `save_note` and `read_notes`. Now it can remember that you're allergic to nuts, even tomorrow. But:

- Ask before you save something about a person.
- Let people see their notes and delete them.
- Never save passwords.

## Debugging: write everything down

With normal code, the error tells you the line. With an AI app, there's often no error at all, just a strange answer. So you need a **log**: a diary of every call.

`aikit` already keeps one, in `storage/log.jsonl`. Look at your last calls:

```text
uv run python -m aikit.log
```

You see the time, the tokens, the tools it asked for, and the answer. The file has one JSON object on each line. That's why it ends in `.jsonl`. The log contains what people wrote, so treat it as private.

## Finding the problem

Walk through the log from the start and look for the **first** thing that's wrong:

1. **What did the model see?** Look at the full prompt. Is something missing?
2. **Did it choose the right tool?** If not, improve the description.
3. **Were the inputs right?** If not, explain the input better, or give an example.
4. **What did the tool give back?** Too much, too little, an error?
5. **Was only the answer bad?** Then change the rules, or try a better model.

Most of the time, it's number 1.

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_summary_memory.py
uv run python examples/02_read_the_log.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 30](../../practice/PRACTICE.md#lesson-30).
