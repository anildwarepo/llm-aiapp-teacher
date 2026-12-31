# PROJECT 4: SCHOOL AGENT (your version)
# Run it from the main folder:  uv run streamlit run projects/04-school-agent/app.py
import streamlit as st

from aikit.agent import Tool, run_agent
from aikit.database import run_sql, schema_text  # for step 1
from aikit.index import search
from aikit.mcp_tools import MICROSOFT_LEARN, SCHOOL_SERVER, mcp_tools  # for steps 2 and 5

RULES = "You help students at Pinewood Falls Middle School. Look things up with your tools. Never guess."


def text_input(name):
    """The schema for a tool with one text input."""
    return {"type": "object", "properties": {name: {"type": "string"}}, "required": [name]}


def search_docs(query):
    return "\n\n".join(f"[{hit['source']}] {hit['text']}" for hit in search(query))


tools = [
    Tool("search_docs", "Search the school's rules and guides.", text_input("query"), search_docs),
    # STEP 1: a tool called run_sql
    # STEP 4: a tool called save_note
]
# STEP 2: tools += mcp_tools(SCHOOL_SERVER)

st.set_page_config(page_title="School agent", page_icon="🤖")
st.title("🤖 School agent")

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": RULES}]
messages = st.session_state.messages

# The list also holds tool messages. We only show what people said and the answers.
for message in messages:
    if message["role"] in ("user", "assistant") and message["content"]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

if text := st.chat_input("Ask me about the school"):
    messages.append({"role": "user", "content": text})
    with st.chat_message("user"):
        st.markdown(text)
    with st.chat_message("assistant"):
        # STEP 3: on_step=... is called with (call, result) after each tool
        # STEP 6: max_steps=...
        reply = run_agent(messages, tools)
        st.markdown(reply.text)
