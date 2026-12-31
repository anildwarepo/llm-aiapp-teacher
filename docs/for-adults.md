# For Parents and Teachers

## What this is

A self-paced course for grade 8 and up, with no coding experience needed. It has 34 lessons and 4 projects. Students write real code, and automatic checks tell them if it's right.

## Cost

**It can be free from start to finish.** Practice mode uses a pretend model on the student's computer. Embeddings and the databases also run locally. [Ollama](https://ollama.com) runs real models on your own computer for free.

A paid provider makes the later parts more fun. With a small model, the whole course should cost very little, usually well under a few dollars. But a mistake in a loop can call the API many times, so:

1. Set a **hard spending limit** or use prepaid credit without automatic top-up.
2. Make a key **only for this course**, so that you can delete it.
3. Choose a small model like `gpt-6-luna`.
4. Look at the provider's usage page now and then.

## Accounts

Most providers only allow adults to have an API account, and have rules about use by minors. Please read them. The account should be yours, and you decide how the key is used.

**Schools that use Microsoft Foundry:** with `AI_AUTH=entra`, there are no keys that could leak. Each student signs in with `az login`. Give them only the role *Cognitive Services OpenAI User* on one resource, and set a low token limit on the deployment.

## Safety

- Real models can be wrong, unfair or inappropriate. Providers have filters, but none is perfect. Stay close when a student first uses a real model.
- Everything typed into the apps is sent to the chosen provider. In practice mode and with Ollama, it stays on the computer.
- Lessons 17 and 33 are about privacy, bias, honest use at school and the risks of agents. Please don't skip them.
- `storage/log.jsonl` keeps a record of the calls on the computer. You can read it together, or switch it off with `AI_LOG=off` in the `.env` file.
- Lesson 32 connects to Microsoft Learn, a public documentation service. It needs no account.

## All data is made up

Pinewood Falls Middle School, its students and its teachers don't exist.

## Helping without knowing how to code

Ask: "What did you expect? What happened? What does the last line of the error say?" That solves more problems than you'd think.

## Checking the solutions

All finished solutions can be tested with this command:

```text
uv run pytest --solutions lessons
```
