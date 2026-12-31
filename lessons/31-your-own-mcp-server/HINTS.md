# Hints for Lesson 31

**Exercise 1.** One line. The class is already imported.

**Exercise 2.** Write a function **inside** the function, with `@mcp.tool()` above it. Look at the README. You don't need a `return` for the outer one.

**Exercise 3.** The same shape. `menu.get(day.lower(), "no lunch")` does the work.

**Exercise 4.** `answer = await client.list_tools()`, then go through `answer.tools` and take each `.name`.

**Exercise 5.** `result = await client.call_tool(name, args)`. Check `result.is_error` first. The text is in `result.content[0].text`.
