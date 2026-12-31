# PROJECT 2: ASK MY DOCUMENTS (your version)
# Run it from the main folder:  uv run streamlit run projects/02-ask-my-documents/app.py
import streamlit as st

from aikit import ask  # you need this for step 2
from aikit.index import index, search

RULES = "You answer questions about a school."  # STEP 2: write better rules


def make_prompt(question, hits):
    # STEP 1: put "Sources:", every hit as "[source] text", and "Question: ..." together
    return question


st.set_page_config(page_title="Ask my documents", page_icon="📚")
st.title("📚 Ask my documents")

with st.sidebar:
    if st.button("Index the documents"):
        index()  # STEP 4: show what it gives back, for example with st.write

question = st.text_input("Your question", placeholder="Can I bring my phone to class?")
if question:
    hits = search(question)
    # STEP 3: is hits[0]["score"] very low? Then say "I don't know."
    # STEP 2: ask the model, and show the answer with st.markdown
    st.subheader("Sources")
    for hit in hits:
        with st.expander(f"{hit['source']} (score {hit['score']})"):
            st.text(hit["text"])
