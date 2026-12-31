# Lesson 10: What Does It Cost?

**You will learn:** how to work out the price of an AI app before you build it.

## The price list

Providers charge for tokens, and the price is for **one million** of them. Output costs more than input, often about 5 times as much.

| Model | Input | Output | Good for |
|---|---|---|---|
| `gpt-6-luna` | $0.10 | $0.50 | quick, simple jobs |
| `claude-haiku-5-5` | from $0.10 | from $0.50 | quick, simple jobs |
| `gpt-6-sol` | $2.00 | $10.00 | harder jobs |
| `claude-sonnet-5-6` | $2.00 | $10.00 | harder jobs |
| `gpt-6-astra` | $10.00 | $50.00 | the hardest jobs |

These are dollars per million tokens, checked in December 2026. **Prices change all the time**, so look them up: [OpenAI](https://developers.openai.com/api/docs/pricing), [Claude](https://platform.claude.com/docs/en/about-claude/pricing), [Foundry](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

## The formula

```python
input_tokens = 2000
output_tokens = 500
cost = (input_tokens * 0.10 + output_tokens * 0.50) / 1_000_000
print(f"${cost:.5f}")  # $0.00045
```

Python lets you write `1_000_000`, so you can count the zeros. `:.5f` means "5 digits after the point".

That's tiny! But one call is never just one call:

> 500 students x 10 questions a day x 30 days = 150,000 calls = $67.50 a month

With a model that costs 20 times more, it's $1,350.

## Six ways to spend less

1. Start with the **smallest model** that does the job well.
2. Send **less text**. Trim old messages, and send only the chunks that matter.
3. Ask for **short answers**, and set a limit.
4. **Save answers** to questions that come up again and again.
5. Use **prompt caching**. Many providers charge much less for text they've just seen, if it's at the start of your message. So put the parts that never change first.
6. Set a **spending limit** in your provider's settings. Do this before anything else!

> **Ask an adult first.** Accounts need a payment card, and most providers require you to be 18. A parent or teacher can make the account and set a low limit, like $5. Or use practice mode or Ollama, which are free.

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_compare_models.py
uv run python examples/02_real_call.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 10](../../practice/PRACTICE.md#lesson-10).
