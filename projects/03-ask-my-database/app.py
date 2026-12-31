# PROJECT 3: ASK MY DATABASE (your version)
# Run it from the main folder:  uv run streamlit run projects/03-ask-my-database/app.py
import streamlit as st

from aikit import ask  # you need this for step 2
from aikit.database import run_sql, schema_text

RULES = "You write SQLite queries."  # STEP 1: add schema_text() and notes


def to_sql(question):
    # STEP 2: ask the model with RULES, and remove ``` from the answer
    return question  # for now, you have to type SQL yourself


st.set_page_config(page_title="Ask my database", page_icon="🗃️")
st.title("🗃️ Ask my database")
with st.expander("The tables"):
    st.code(schema_text(), language="sql")

question = st.text_input("Your question", placeholder="SELECT name, day FROM clubs")
if question:
    sql = to_sql(question)
    # STEP 4: put this in a try, inside a loop of at most 3 tries
    columns, rows = run_sql(sql)
    st.dataframe([dict(zip(columns, row)) for row in rows])
    # STEP 3: show the SQL with st.code(sql, language="sql")
    # STEP 5: ask for one sentence that answers the question
