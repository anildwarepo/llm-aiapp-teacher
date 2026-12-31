# Lesson 11: Your First API Call

**You will learn:** what an API is, how to connect to a provider, and how to send your first message to a real model.

## What is an API?

An **API** is a way for programs to talk to each other. A waiter is a good picture: you order from the menu, the waiter tells the kitchen, and the food comes back. You never see the kitchen.

Your program sends a **request** over the internet, and the provider's computer sends back a **response**. Both are JSON (Lesson 6).

```python
from openai import OpenAI

client = OpenAI(api_key="...", base_url="https://api.openai.com/v1")
```

Many companies copied OpenAI's message format. So one library can talk to almost all of them: you change the address, the key and the model name. That's what this course does.

## Proving who you are

| Way | How it works | Used by |
|---|---|---|
| **API key** | a long secret password for your program | almost every provider |
| **Entra ID** | you sign in with your Microsoft account, and your program gets a pass that ends after about an hour | Microsoft Foundry |

Entra ID is safer for companies, because there's no key that could leak.

## Keep your key secret!

Anyone who has your key can spend your money.

- Put it in the `.env` file, **never** in your code. Git is told to ignore `.env`.
- Never paste it into a chat, a screenshot or a homework file.
- Did it leak? Delete it on the provider's website right away and make a new one.

## Pick your provider

From the main folder of the course, copy the example settings:

```text
cp .env.example .env
```

(In the old Windows Command Prompt, write `copy` instead of `cp`.) Open `.env` in your editor. Exactly one provider should be switched on. To switch a line on, remove the `#` in front of it.

**Practice mode** is already on. It's free and works offline, but it's a pretend model that only knows the questions in this course.

**OpenAI:** make a key at <https://platform.openai.com/api-keys> with an adult.

**Microsoft Foundry with a key:** in the [Foundry portal](https://ai.azure.com), deploy a model. Copy the address and the key. The address must end in `/openai/v1/`. `AI_MODEL` is the name of **your deployment**.

**Microsoft Foundry with Entra ID:** the same, but set `AI_AUTH=entra` and leave out the key. Install the [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli), then sign in:

```text
az login
```

Your account also needs permission to use the model. The owner of the resource can give you the role **Cognitive Services OpenAI User**.

**Claude:** make a key at <https://platform.claude.com>. It works here through Claude's OpenAI-style address, which is meant for trying things out. For a serious app, use Claude's own library.

**Ollama:** a free model that runs on your computer. Install it from <https://ollama.com>, then run `ollama pull llama3.2`. Small models make more mistakes, which is a lesson too!

**Another provider:** use `custom` with the address from their docs.

## Check that it works

```text
uv run python -m aikit.check
```

## Two ways to call

Example 1 shows the plain library, with everything visible. After that we use the short way:

```python
from aikit import ask

print(ask("Why is the sky blue?"))
```

`aikit` is a small helper made for this course. Open `aikit/llm.py` to see what it does.

> Everything you send goes to another company's computer. Don't send your full name, address, phone number, passwords or photos.

## Common mistakes

| You see | Fix |
|---|---|
| `SetupError` | Something in `.env` is missing. The message says what. |
| `AuthenticationError` (401) | The key is wrong, or you're not signed in with `az login`. |
| `PermissionDeniedError` (403) | Your account isn't allowed to use this model. Ask the owner. |
| `NotFoundError` (404) | Check the model name and the address. On Foundry, use the deployment name. |
| `RateLimitError` (429) | Too many calls, or no money left in the account. |

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_plain_call.py
uv run python examples/02_short_way.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 11](../../practice/PRACTICE.md#lesson-11).
