# Project 2: Ask My Documents

**Do this after Lesson 24.** You'll use embeddings, ChromaDB, chunking and RAG.

A page where you ask the school's documents a question. You get a short answer, and you can open the sources to check it.

```text
You:  Can I bring my phone to class?
App:  No. Phones stay in your locker, switched off, all day. [technology.md]
      > Sources (3)
```

## Start it

In the **main folder** of the course:

```text
uv run streamlit run projects/02-ask-my-documents/app.py
```

## Your job

Open `app.py`. The page shows the chunks it found, but there's no answer yet.

1. **Prompt.** Finish `make_prompt`, so it puts all chunks and the question together.
2. **Answer.** Call `ask` with the prompt and good rules. Show the answer above the sources.
3. **Honest.** If the best score is very low, say "I don't know" without asking the model.
4. **Index button.** Show in the sidebar what `index()` did: added, updated, skipped, removed.
5. **Your own data.** Put your own `.md` file into `data/docs` (nothing private!), click the button and ask about it.

## Test it

Try all the questions in `data/eval/rag.json`. How many are right? Write down your score, change **one** thing, and test again.

## Extra challenges

- Let the user choose how many chunks to use with `st.slider`.
- Remember the conversation. Ask the model to rewrite "Who leads it?" as a full question before you search.
- Warn the user if the answer names a source that wasn't found (Lesson 23, exercise 5).

## See a finished version

```text
uv run streamlit run projects/02-ask-my-documents/solution.py
```
