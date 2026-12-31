# LLM App Teacher

Learn to build AI apps, from your very first line of Python to your own agent. Made for grade 8 and up. **You don't need to know how to code.**

You will build a chatbot, an app that answers questions about documents (RAG), an app that turns plain English into database queries (NL to SQL), and an agent that uses tools.

**Everything works for free and offline** in practice mode, with a pretend model. When you're ready, connect a real one: OpenAI, Microsoft Foundry (with an API key or Entra ID), Claude, Ollama or another provider.

**Read it as a website:** <https://anildwarepo.github.io/llm-aiapp-teacher/>

## Start here

1. Read [What are AI apps?](docs/what-are-ai-apps.md) (5 minutes)
2. [Set up your computer](docs/00-setup.md)
3. Open [Lesson 1](lessons/01-hello/README.md)
4. Tick off what you finish in [PROGRESS.md](PROGRESS.md)

For parents and teachers: [read this first](docs/for-adults.md). It covers costs, accounts and safety.

## How it works

Every lesson is a folder:

| File | What it's for |
|---|---|
| `README.md` | Read this first. It explains the idea. |
| `examples/` | Finished programs. Run them, then change them. |
| `exercises.py` | Your turn! Replace each `todo()` with your code. |
| `HINTS.md` | Small nudges for when you're stuck. |
| `solutions.py` | Full answers. Look here last. |

Open a terminal **in the lesson's folder** and use these:

```text
cd lessons/01-hello
uv run python examples/01_hello.py
uv run pytest
uv run pytest -k ex1
```

The last three commands run an example, check all your answers, and check only exercise 1.

**At the start, every exercise says `TO DO`. That's normal!** Your job is to turn them into dots, one by one.

After the exercises, build something real: **[PRACTICE.md](practice/PRACTICE.md)** has ideas for every lesson.

## The lessons

**Part 1: Python from zero**

| # | Lesson | You'll learn |
|---|---|---|
| 1 | [Hello, Python!](lessons/01-hello/README.md) | printing, variables, f-strings |
| 2 | [Text and Numbers](lessons/02-text-and-numbers/README.md) | math, working with text, asking the user |
| 3 | [Decisions and Loops](lessons/03-decisions-and-loops/README.md) | `if`, `for`, `while` |
| 4 | [Functions](lessons/04-functions/README.md) | inputs, `return`, handing over functions |
| 5 | [Lists and Dictionaries](lessons/05-lists-and-dictionaries/README.md) | the shape of every AI conversation |
| 6 | [Files and JSON](lessons/06-files-and-json/README.md) | saving data, CSV, two kinds of data |
| 7 | [Errors and Objects](lessons/07-errors-and-objects/README.md) | `try`, classes, libraries |

**Part 2: How LLMs work**

| # | Lesson | You'll learn |
|---|---|---|
| 8 | [What Is an LLM?](lessons/08-what-is-an-llm/README.md) | guessing the next word, hallucinations |
| 9 | [Tokens and Context Windows](lessons/09-tokens-and-context/README.md) | input and output tokens, why chats grow |
| 10 | [Cost](lessons/10-cost/README.md) | prices, and how to spend less |
| 11 | [Your First API Call](lessons/11-first-api-call/README.md) | APIs, keys, Entra ID, choosing a provider |

**Part 3: Talking to models**

| # | Lesson | You'll learn |
|---|---|---|
| 12 | [Messages and Roles](lessons/12-messages-and-roles/README.md) | system, user and assistant messages, memory |
| 13 | [Key Parameters](lessons/13-key-parameters/README.md) | temperature, limits, reasoning effort |
| 14 | [Prompting and Chain of Thought](lessons/14-prompting-and-reasoning/README.md) | clear instructions, thinking in steps |
| 15 | [Structured Output](lessons/15-structured-output/README.md) | getting JSON your program can use |
| 16 | [Streaming, Errors and Retries](lessons/16-streaming-and-errors/README.md) | apps that feel fast and don't break |
| 17 | [Guardrails and Safety](lessons/17-guardrails-and-safety/README.md) | checks, privacy, fairness, honesty |
| | **[Project 1: Chatbot](projects/01-chatbot/README.md)** | a web page with chat history |

**Part 4: Searching by meaning**

| # | Lesson | You'll learn |
|---|---|---|
| 18 | [Embeddings](lessons/18-embeddings/README.md) | meaning as numbers, comparing models |
| 19 | [Vector Search](lessons/19-vector-search/README.md) | build your own vector store |
| 20 | [ChromaDB](lessons/20-chromadb/README.md) | a real vector database on your computer |

**Part 5: RAG**

| # | Lesson | You'll learn |
|---|---|---|
| 21 | [Chunking](lessons/21-chunking/README.md) | what RAG is, cutting up documents |
| 22 | [Idempotent Indexing](lessons/22-idempotent-indexing/README.md) | loading data again and again, safely |
| 23 | [RAG](lessons/23-rag/README.md) | answers with sources |
| 24 | [Evaluation](lessons/24-evaluation/README.md) | measuring if it's any good |
| | **[Project 2: Ask My Documents](projects/02-ask-my-documents/README.md)** | questions about the school's guides |

**Part 6: Questions to a database**

| # | Lesson | You'll learn |
|---|---|---|
| 25 | [SQL Basics](lessons/25-sql-basics/README.md) | tables, filters, counting, joins |
| 26 | [NL to SQL](lessons/26-nl-to-sql/README.md) | from plain English to a query |
| 27 | [Safe SQL](lessons/27-safe-sql/README.md) | strong walls, and queries that fix themselves |
| | **[Project 3: Ask My Database](projects/03-ask-my-database/README.md)** | tables and charts from a question |

**Part 7: Agents**

| # | Lesson | You'll learn |
|---|---|---|
| 28 | [Function Calling](lessons/28-function-calling/README.md) | giving a model tools |
| 29 | [What Is an Agent?](lessons/29-agents/README.md) | the think, act, look loop |
| 30 | [Memory and Debugging](lessons/30-memory-and-debugging/README.md) | summaries, notes, reading the log |
| 31 | [Your Own MCP Server](lessons/31-your-own-mcp-server/README.md) | sharing your tools with any app |
| 32 | [A Public MCP Server](lessons/32-public-mcp-server/README.md) | using Microsoft Learn from your agent |
| 33 | [Agent Safety](lessons/33-agent-safety/README.md) | hidden orders, asking first, fences |
| 34 | [Choosing an Approach](lessons/34-choosing-an-approach/README.md) | planning your own app |
| | **[Project 4: School Agent](projects/04-school-agent/README.md)** | everything in one assistant |

## When you need help

- **[Stuck?](docs/stuck.md)** What to do, step by step
- **[Reading error messages](docs/reading-errors.md)** The most useful skill in this course
- **[Cheat sheet](docs/cheatsheet.md)** All the code patterns on one page
- **[Glossary](docs/glossary.md)** What the words mean

## What's in the box

| Folder | What it is |
|---|---|
| `lessons`, `projects`, `practice` | the course |
| `data/docs` | 8 guides of a made-up school, for RAG |
| `data/tables` | 6 CSV files about the same school, for SQL |
| `data/eval` | test questions with answers |
| `aikit` | the small toolbox behind the lessons. Read it! |
| `mcp_server` | an MCP server with school tools |
| `storage` | made by the programs: database, vectors, chats, log. You can delete it at any time |

These build the data. You can run them as often as you like:

```text
uv run python -m aikit.database
uv run python -m aikit.index
```

## Tips for learning

- **Type the code yourself.** Don't copy and paste. Your fingers learn too.
- **Don't let an AI do the exercises.** Ask it to explain an error, not to write the answer.
- **Guess before you run.** Being surprised is how you learn.
- **Break things on purpose.** Look for `TRY IT` in the examples.
- **A little every day** beats a lot once a week.
