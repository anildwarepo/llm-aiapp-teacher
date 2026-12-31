# PROJECT 3: ASK MY DATABASE (finished version)
# Run it from the main folder:  uv run streamlit run projects/03-ask-my-database/solution.py
import streamlit as st

from aikit import ask, chat
from aikit.config import provider
from aikit.database import run_sql, schema_text

RULES = f"""You write SQLite queries for a school database. These are the tables:
{schema_text()}

Notes:
- returned_on is NULL while a book is still out.
- Dates are text, like 2026-11-20.
- For the most, longest or biggest, give back the name and the number.
Answer with one SELECT query and nothing else.
If the tables can't answer the question, write: SELECT 'The database does not know that' AS answer"""
EXAMPLES = ["Which club has the most members?", "How many students are in each grade?", "What is the most popular book?"]
TRIES = 3


def clean(text):
    return text.replace("```sql", "").replace("```", "").strip()


def answer(question):
    """Ask for SQL, run it, and let the model fix its mistakes. Gives (sql, columns, rows, error)."""
    messages = [{"role": "system", "content": RULES}, {"role": "user", "content": question}]
    sql = error = ""
    for _ in range(TRIES):
        sql = clean(chat(messages).text)
        try:
            columns, rows = run_sql(sql)  # read-only, with a time limit
            return sql, columns, rows, None
        except Exception as problem:
            error = str(problem)
            messages.append({"role": "assistant", "content": sql})
            messages.append({"role": "user", "content": f"That failed: {error}. Write a better query."})
    return sql, [], [], error


def explain(question, columns, rows):
    return ask(
        f"Question: {question}\nColumns: {columns}\nRows: {rows[:20]}\n"
        "Answer the question in one sentence. Use only these rows."
    )


st.set_page_config(page_title="Ask my database", page_icon="🗃️")
with st.sidebar:
    st.header("The tables")
    st.code(schema_text(), language="sql")

st.title("🗃️ Ask my database")
picked = st.pills("Try one of these", EXAMPLES)
question = st.chat_input("Ask about students, clubs, books or lunch") or picked

if question:
    st.subheader(question)
    try:
        with st.spinner("Thinking..."):
            sql, columns, rows, error = answer(question)
    except Exception as problem:
        print("ERROR:", problem)
        st.error("The AI can't answer right now. Check your settings with: uv run python -m aikit.check")
        st.stop()

    if error:
        st.warning("I couldn't find a query that works. Can you ask in a different way?")
    elif not rows:
        st.info("The query worked, but nothing fits.")
    else:
        if provider() != "practice":  # the practice model can't write this sentence
            st.markdown(explain(question, columns, rows))
        table = [dict(zip(columns, row)) for row in rows]
        st.dataframe(table, hide_index=True)
        if len(columns) == 2 and len(rows) > 1 and isinstance(rows[0][1], (int, float)):
            st.bar_chart(table, x=columns[0], y=columns[1])
    with st.expander("The SQL"):
        st.code(sql, language="sql")
        if error:
            st.caption(f"Last error: {error}")
