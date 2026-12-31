# Lesson 8: What Is an LLM?

**You will learn:** how an AI like ChatGPT or Claude writes text, and why it sometimes makes things up.

## A very good guesser

**LLM** stands for **Large Language Model**. It does one thing: it looks at some text and guesses what comes next.

> The cat sat on the ___

You thought "mat" or "sofa", not "homework". You've read a lot of sentences, so you know what fits. An LLM has read a huge part of the internet and many books. It writes one small piece, adds it to the text, and guesses again. And again, until the answer is done.

## How it learned

1. **Training.** The model saw billions of sentences with the next word hidden. Each time it guessed wrong, its internal numbers were adjusted a tiny bit. These numbers are called **weights** (or parameters), and big models have billions of them.
2. **Fine-tuning.** People then taught it to follow instructions, be helpful and say no to dangerous requests.
3. **Using it.** Now the weights are frozen. Your chats don't change them. This step is called **inference**.

## What this means for you

- **It has no fact table inside.** It has patterns. Often they give the right answer, and sometimes they don't.
- **It has a cutoff date.** It knows nothing that happened after its training, unless you tell it.
- **It doesn't know your data.** It has never seen your school's lunch menu.
- **It can sound sure and be wrong.** That is called a **hallucination**.

## Why models hallucinate

The model picks words that *fit*, and a made-up answer can fit perfectly. Ask about a book that doesn't exist, and you may get a lovely summary of it.

How to fight it (you'll learn all of these):

| Trick | Lesson |
|---|---|
| Allow it to say "I don't know" | 14 |
| Give it the facts and ask it to use only those | 23 |
| Let it use a calculator or a database | 28 |
| Test your app with questions you know the answers to | 24 |
| Check important facts yourself | always |

## Is it alive?

No. It has no feelings and no plans, even when it writes "I'm happy to help!". It writes that because people write that.

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_tiny_model.py
uv run python examples/02_next_word_chances.py
```

The examples build a tiny language model. It has only read a few sentences, but the idea is the same: guess the next word.

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 8](../../practice/PRACTICE.md#lesson-8).
