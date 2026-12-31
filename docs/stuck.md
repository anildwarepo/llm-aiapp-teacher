# Stuck?

Everybody gets stuck. It's a normal part of coding, not a sign that you're bad at it. Go through this list from the top.

1. **Read the last line of the error.** It usually says what's wrong. See [Reading errors](reading-errors.md).

2. **Is the file saved?** This happens to everyone.

3. **Check only one exercise:** `uv run pytest -k ex2`

4. **Look inside.** Add `print(...)` lines to see what your variables really contain. Pytest shows them when a test fails.

5. **Say it out loud.** Explain your code line by line to a friend, a pet or a toy. Really! It works.

6. **Look at the examples again.** The answer often looks a lot like one of them.

7. **Read the hint** in `HINTS.md`. Just the one for your exercise.

8. **Take a break.** Walk around, or sleep on it. Your brain keeps working on it.

9. **Look at the solution.** After you've really tried, it's fine! But read it until you understand every line, close it, and write it yourself.

## May I ask an AI?

Yes, but ask it to **teach** you, not to do it for you:

- Good: "What does this error mean? Don't give me the solution."
- Not so good: "Solve exercise 3."

## The model gives strange answers

| Problem | Try |
|---|---|
| Answers start with `[practice]` | That's practice mode. Pick a real provider in `.env` (Lesson 11). |
| It makes things up | Give it sources, and allow "I don't know" (Lesson 23). |
| It forgets what you said | Send the whole list of messages (Lesson 12). |
| The search finds the wrong things | Is `EMBED_PROVIDER` still `toy`? Try `local`. |
| You don't know what happened | Run `uv run python -m aikit.log` (Lesson 30). |

## I broke something

**A file:** if you used Git, this brings back the original. **It deletes your changes to that file:**

```text
git checkout -- exercises.py
```

No Git? Download the course again and copy the file over.

**The data:** delete the folder `storage`. This also deletes your saved chats and notes. The database and the vectors come back by themselves:

```text
uv run python -m aikit.database
uv run python -m aikit.index
```

## Something else is going on

| Problem | Try |
|---|---|
| The program never stops | Ctrl + C. You probably have an endless loop. |
| A file can't be found | Is your terminal in the right folder? Lessons run in their own folder, projects in the main folder. |
| The project page doesn't change | Save the file, then click **Rerun** on the page. |
| `Port 8501 is already in use` | The page is still running in another terminal. Stop it there with Ctrl + C. |
