# Setting Up Your Computer

New here? Read [What are AI apps?](what-are-ai-apps.md) first.

You only do this once. You need the internet, and you might need an adult's permission to install programs.

## 1. Install uv

**uv** is a helper that installs Python and everything else this course needs. You don't have to install Python yourself.

**Mac or Linux:** open the Terminal app, paste this line and press Enter:

```text
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows:** open PowerShell, paste this line and press Enter:

```text
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Then **close the terminal and open a new one**. Check that it worked:

```text
uv --version
```

You should see a version number.

## 2. Get an editor

[Visual Studio Code](https://code.visualstudio.com) is free and works well. Install the extension called **Python**. If your editor has an AI that finishes your code, switch it off for this course. You learn by doing it yourself!

## 3. Get this course

If you have Git:

```text
git clone https://github.com/anildwarepo/llm-aiapp-teacher.git
cd llm-aiapp-teacher
```

No Git? On the GitHub page, click **Code**, then **Download ZIP**, and unzip it.

## 4. Learn five terminal commands

The terminal is a place to type commands. It's always "in" one folder.

| Command | What it does |
|---|---|
| `pwd` (in the old Windows Command Prompt: `cd`) | Where am I? |
| `ls` (in the old Windows Command Prompt: `dir`) | What's in this folder? |
| `cd lessons` | Go into the folder `lessons` |
| `cd ..` | Go back up one folder |
| Ctrl + C | Stop a program |

The **up arrow** brings back your last command. The **Tab** key finishes long names for you.

In VS Code you can open a terminal with the menu **Terminal > New Terminal**. You can also right-click a folder and choose **Open in Integrated Terminal**, which puts you in the right place.

## 5. Install the course

From the main folder of the course:

```text
uv sync
```

This downloads Python and the libraries. It can take a few minutes.

## 6. Make your settings file

Copy the example. The copy must be called `.env`, with a dot in front:

```text
cp .env.example .env
```

In the old Windows Command Prompt, write `copy` instead of `cp`. It starts in **practice mode**, which is free and needs no account. In Lesson 11 you can connect a real AI.

## 7. Try it

```text
uv run python -m aikit.check
```

The first time, this also downloads the embedding model (80 MB). At the end you should see `Everything works!`. Now run your first program:

```text
cd lessons/01-hello
uv run python examples/01_hello.py
```

It says hello! Go to [Lesson 1](../lessons/01-hello/README.md).

## Problems?

| You see | Try |
|---|---|
| `command not found: uv` / `'uv' is not recognized` | Close the terminal and open a new one. If it still happens, install uv again. |
| `can't open file ... No such file or directory` | You're in the wrong folder, or there's a typo. Use `cd` to go to the lesson's folder. |
| `No module named 'aikit'` | Start programs with `uv run python`, from inside the course folder. |
| The check can't download the model | Set `EMBED_PROVIDER=toy` in `.env`. It works offline, but it's less smart. |
| A download is blocked | School networks sometimes do that. Try it at home, or ask your teacher. |
