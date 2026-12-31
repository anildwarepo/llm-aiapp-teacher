# PROJECT 1: CHATBOT (finished version)
# Run it from the main folder:  uv run streamlit run projects/01-chatbot/solution.py
import json
import re
from datetime import datetime

import streamlit as st

from aikit import stream
from aikit.config import ROOT, model, provider

PEOPLE = {
    "Pip the otter": "You are Pip, a cheerful otter who helps students. Use at most 4 sentences.",
    "Study coach": "You are a study coach for grade 8. Don't give the solution right away. Give a hint and ask a question.",
    "Storyteller": "You tell short, exciting stories that are fine for all ages.",
}
MAX_LETTERS = 2000
KEEP = 20  # send only the newest messages, so long chats stay cheap
CHATS = ROOT / "storage" / "chats"


def save(name, messages):
    CHATS.mkdir(parents=True, exist_ok=True)
    (CHATS / f"{name}.json").write_text(json.dumps(messages, ensure_ascii=False, indent=2), encoding="utf-8")


def load(name):
    return json.loads((CHATS / f"{name}.json").read_text(encoding="utf-8"))


def new_name():
    return datetime.now().strftime("%Y-%m-%d %H-%M-%S")


def title_of(name):
    """The first question, so you can find a chat again."""
    messages = load(name)
    return messages[0]["content"][:28] if messages else "Empty chat"


def hide_emails(text):
    return re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[EMAIL]", text)


st.set_page_config(page_title="Chatbot", page_icon="🦦")

if "name" not in st.session_state:
    st.session_state.name, st.session_state.messages = new_name(), []
messages = st.session_state.messages

with st.sidebar:
    st.header("Chats")
    if st.button("New chat", type="primary", width="stretch"):
        st.session_state.name, st.session_state.messages = new_name(), []
        st.rerun()
    for name in sorted((path.stem for path in CHATS.glob("*.json")), reverse=True)[:10]:
        if st.button(title_of(name), key=name, width="stretch", disabled=name == st.session_state.name):
            st.session_state.name, st.session_state.messages = name, load(name)
            st.rerun()
    st.divider()
    person = st.selectbox("Who do you want to talk to?", list(PEOPLE))
    st.caption(f"{provider()}: {model()}. You're talking to an AI, and it can be wrong.")

st.title("🦦 Chatbot")
if not messages:
    st.write("Ask me anything! Please don't share personal information.")
for message in messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if text := st.chat_input("Type a message"):
    if len(text) > MAX_LETTERS:
        st.warning(f"That's too long. Please use fewer than {MAX_LETTERS} letters.")
        st.stop()
    text = hide_emails(text)
    question = {"role": "user", "content": text}
    with st.chat_message("user"):
        st.markdown(text)

    with st.chat_message("assistant"):
        try:
            to_send = [{"role": "system", "content": PEOPLE[person]}] + messages[-KEEP:] + [question]
            answer = st.write_stream(stream(to_send))
        except Exception as error:
            print("ERROR:", error)  # for you, in the terminal
            st.error("The AI can't answer right now. Check your settings with: uv run python -m aikit.check")
            st.stop()
    # Only now, so the history never has a question without an answer
    messages += [question, {"role": "assistant", "content": answer}]
    save(st.session_state.name, messages)
