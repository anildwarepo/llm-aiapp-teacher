# A workflow: YOU decide the steps. The model only sorts the question.
import json

from aikit import ask, chat
from aikit.database import run_sql, schema_text
from aikit.index import search

SCHEMA = {
    "type": "object",
    "properties": {"counting": {"type": "boolean", "description": "True if we must count or compare data"}},
    "required": ["counting"],
    "additionalProperties": False,
}


def needs_counting(question):
    # A clear rule first. It's free and quick, so we only ask the model if we have to.
    if question.lower().startswith("how many"):
        return True
    if question.lower().startswith(("when", "where", "can i")):
        return False
    return json.loads(chat([{"role": "user", "content": question}], schema=SCHEMA).text)["counting"]


def from_database(question):
    sql = ask(question, system=f"You write SQLite queries. Tables:\n{schema_text()}\nOnly write SQL.")
    return str(run_sql(sql.replace("```sql", "").replace("```", ""))[1])


def from_documents(question):
    sources = "\n\n".join(f"[{hit['source']}] {hit['text']}" for hit in search(question))
    return ask(f"Sources:\n{sources}\n\nQuestion: {question}", system="Answer only from the sources.")


for question in ["How many students are in grade 8?", "When does Chess Club meet?"]:
    way = from_database if needs_counting(question) else from_documents
    print(question, f"\n   {way.__name__}: {way(question)}")

# TRY IT: add a third way, for questions that need no data at all.
