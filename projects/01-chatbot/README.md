# Project 1: Chatbot

**Do this after Lesson 17.** You'll use messages, streaming, guardrails and files.

A chatbot with a clean web page. It remembers the conversation, writes its answers live, and keeps your chats for next time.

## New: Streamlit

**Streamlit** turns a Python file into a web page. There's one thing to know: it runs your **whole file again**, from top to bottom, after every click or message. Normal variables start over each time. Things you want to keep go into `st.session_state`, which works like a dictionary.

| Write | You get |
|---|---|
| `st.title("Hi")` | a big heading |
| `st.chat_input("Message")` | the box for typing. Gives the text, or `None` |
| `with st.chat_message("user"):` | a chat bubble. Put things inside it |
| `st.markdown(text)` | text |
| `st.write_stream(stream(messages))` | text that appears live. Gives back the whole answer |
| `with st.sidebar:` | the area on the left |

## Start it

In the **main folder** of the course:

```text
uv run streamlit run projects/01-chatbot/app.py
```

Your browser opens. Stop it with Ctrl + C in the terminal. After you save a change, click **Rerun** on the page.

## Your job

Open `app.py`. The page already works, but it only repeats what you say. Do one step at a time, and look at the page after each.

1. **Answer.** Replace the echo with a real answer from `stream`.
2. **Remember.** Send the system message and the whole history, not just the last message.
3. **Guard.** Check the message before you send it: not too long, and no email addresses (Lesson 17).
4. **Save.** Write the messages to a JSON file after each answer, and load them at the start.
5. **New chat.** Make the button in the sidebar empty the history.
6. **Stay calm.** If something fails, show a kind message instead of a scary error.

## Extra challenges

- Let the user pick a personality in the sidebar with `st.selectbox`.
- Show a guess of how many tokens the chat has.
- When the chat gets long, send only the newest messages (Lesson 9).

## See a finished version

```text
uv run streamlit run projects/01-chatbot/solution.py
```
