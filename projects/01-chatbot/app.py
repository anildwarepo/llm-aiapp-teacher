# PROJECT 1: CHATBOT (your version)
# Run it from the main folder:  uv run streamlit run projects/01-chatbot/app.py
import streamlit as st

from aikit import stream  # you need this for step 1

SYSTEM = "You are Pip, a friendly otter who helps students. Keep answers short."

st.set_page_config(page_title="My chatbot", page_icon="🦦")
st.title("🦦 My chatbot")

# session_state survives when Streamlit runs this file again
if "messages" not in st.session_state:
    st.session_state.messages = []  # STEP 4: load the saved chat here
messages = st.session_state.messages

with st.sidebar:
    if st.button("New chat"):
        pass  # STEP 5: empty the history, then call st.rerun()

# Show the chat so far
for message in messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if text := st.chat_input("Ask me anything"):
    # STEP 3: check the text first. st.warning("...") shows a message, st.stop() ends here.
    messages.append({"role": "user", "content": text})
    with st.chat_message("user"):
        st.markdown(text)

    with st.chat_message("assistant"):
        # STEP 1: replace the next two lines with st.write_stream(stream(...))
        # STEP 2: send the system message + all messages
        # STEP 6: put it in a try, and show st.error("...") if it fails
        answer = f"You said: {text}"
        st.markdown(answer)

    messages.append({"role": "assistant", "content": answer})
    # STEP 4: save the chat here
