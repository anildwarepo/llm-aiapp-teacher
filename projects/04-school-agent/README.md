# Project 4: School Agent

**Do this after Lesson 34.** It puts the whole course together!

One assistant that can search the documents, ask the database, use your MCP server, look things up on the internet and take notes. It decides by itself which tools it needs, and it shows you every step.

```text
You:   When does Robotics Club meet, and how many members does it have?
Agent: > club_info {"name": "Robotics Club"}
       > run_sql {"sql": "SELECT COUNT(*) ..."}
       Robotics Club meets on Tuesdays in Room 114. It has 14 members.
```

## Start it

In the **main folder** of the course:

```text
uv run streamlit run projects/04-school-agent/app.py
```

## Your job

Open `app.py`. The agent has only one tool, `search_docs`.

1. **Database.** Add a `run_sql` tool. Put the schema into its description.
2. **MCP.** Add the tools of your school server with `mcp_tools(SCHOOL_SERVER)`.
3. **Show the steps.** Use `on_step` to show each tool while the agent works.
4. **Notes.** Add a `save_note` tool. It must **not** save right away. It puts the note on a waiting list, and the user clicks a button to say yes.
5. **Internet.** Add Microsoft Learn with a switch that is **off** at the start. Allow only the search tool.
6. **Limits.** Set `max_steps`, and try a question that makes the agent go around in circles.

## Think about it

Remember the rule from Lesson 33: never all three. Does your agent read text from strangers? Does it see private data? Can it send things out? What does the switch in step 5 change?

## Extra challenges

- Write 10 test questions with the tools you expect. Count how often the agent picks the right ones.
- Add your own MCP server with tools for a hobby.
- Give the agent a tool to read the saved notes.

## See a finished version

```text
uv run streamlit run projects/04-school-agent/solution.py
```
