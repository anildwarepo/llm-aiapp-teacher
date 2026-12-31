# Lesson 29: What Is an Agent?

**You will learn:** the loop that turns a chatbot into an agent.

## Chatbot, workflow, agent

| | Who decides the steps? | Example |
|---|---|---|
| **Chatbot** | nobody, it only answers | "What is a comet?" |
| **Workflow** | **you**, in your code | always search, then answer (that's RAG) |
| **Agent** | **the model**, while it works | "Find out which club fits me and what it costs" |

An **agent** is a model that uses **tools** in a **loop** to reach a **goal**.

## The loop

You know it from Lesson 27: try, look, try again.

```text
        +-------------------------------+
        v                               |
goal -> THINK: what do I need next?     |
        |                               |
        +-- a tool -> ACT -> LOOK ------+
        |
        +-- nothing more -> ANSWER
```

In code, it's surprisingly small:

```text
for step in range(max_steps):
    reply = chat(messages, tools=tools)
    messages.append(reply.message)
    if not reply.tool_calls:
        return reply.text                  # done!
    for call in reply.tool_calls:
        result = run the tool
        messages.append(the result)        # the model sees it in the next round
```

It's Lesson 28 inside a `for` loop. The finished version is in `aikit/agent.py`.

## Rules for good agents

1. **Always have a step limit.** An agent can go around in circles, and each round costs money.
2. **Send errors back as text.** "Error: no such city" lets the model try something else.
3. **Few, clear tools.** Five good tools beat fifty confusing ones.
4. **Give a goal and rules** in the system message: "Look things up. Never guess."
5. **Ask a person** before anything that can't be undone (Lesson 33).

## Do you need one?

Agents are flexible, but slower, more expensive and harder to predict. If you can write down the steps in advance, write a workflow. Use an agent when the steps depend on what it finds along the way.

> People also talk about **multi-agent** systems, where several agents share the work. That's useful for big jobs, but start with one good agent.

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_the_loop.py
uv run python examples/02_agent_with_aikit.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 29](../../practice/PRACTICE.md#lesson-29).
