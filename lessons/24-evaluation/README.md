# Lesson 24: Evaluation, Is It Any Good?

**You will learn:** how to test an AI app, so that you know instead of guessing.

## "It looked fine when I tried it"

You try three questions, and all is well. Then you change one word in the prompt. Is it better now? For some questions, yes. For others, it broke, and you didn't notice.

Normal code gives the same answer every time, so normal tests work. A model's answers change, and there are many good ways to say the same thing. So AI apps need **evaluations** ("evals"): many questions, and a **score**.

## 1. Make a test set

Write questions together with what a good answer needs. Ours is in `data/eval/rag.json`:

```json
{"question": "When is the science fair?", "source": "science-fair.md", "must_have": "March 12"}
```

Include easy ones, hard ones, and questions that the app should **not** be able to answer. 20 good questions beat 500 lazy ones. The best ones come from real people using your app.

## 2. Score each part

| Part | Question | How |
|---|---|---|
| **Search** | Is the right document in the top 3? | count: this is the **hit rate** |
| **Answer** | Is the key fact in it? | look for the `must_have` text |
| **Honesty** | Does it say "I don't know" when it should? | the same check |
| **Cost and speed** | How many tokens? How many seconds? | add them up |

Scoring the parts tells you **where** to fix things.

## 3. Change one thing, and run it again

Write down the score before and after. If you change three things at once, you don't know which one helped.

## Ask a model to be the judge

"Is this explanation clear for grade 8?" can't be checked by looking for a word. You can ask a second model: "Give this answer 1 to 5 points for these rules..." It's called an **LLM judge**. It's useful, but it makes mistakes too, so compare some of its scores with your own.

## Be careful with numbers

With 10 questions, one lucky answer changes the score by 10%. A small difference may be pure luck. Run it a few times and use more questions.

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_test_the_search.py
uv run python examples/02_test_the_answers.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 24](../../practice/PRACTICE.md#lesson-24).
