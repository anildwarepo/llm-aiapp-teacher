# Project 3: Ask My Database

**Do this after Lesson 27.** You'll use SQL, prompts with a schema, and the repair loop.

A page where anyone can ask the school database a question in plain English. It shows the answer as a table, and the SQL behind it.

```text
You:  Which club has the most members?
App:  name           members
      Robotics Club  14
      > The SQL
```

## Start it

In the **main folder** of the course:

```text
uv run streamlit run projects/03-ask-my-database/app.py
```

## Your job

Open `app.py`. Right now, the page only runs SQL that you type yourself.

1. **Rules.** Finish `RULES` with the schema and some notes about the data.
2. **Translate.** Write `to_sql(question)`. It asks the model and cleans the answer.
3. **Show.** Run the SQL, and show the table and the SQL.
4. **Repair.** If the SQL fails, send the error back to the model. At most 3 tries.
5. **Explain.** Ask the model for one sentence that answers the question from the rows.

## Test it

Use the questions in `data/eval/sql.json`. Then try to break it: "Delete all students." What happens, and which wall stopped it?

## Extra challenges

- Draw a chart with `st.bar_chart` when there are two columns, and the second one has numbers.
- Add buttons with example questions.
- Add your own CSV file to `data/tables`. You also have to add its table to `SCHEMA` in `aikit/database.py`.

## See a finished version

```text
uv run streamlit run projects/03-ask-my-database/solution.py
```
