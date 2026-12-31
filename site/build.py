"""Builds the website from the course's own files.

    uv run --group site python site/build.py
    uv run python -m http.server -d _site      # then open http://localhost:8000

Nothing is written twice: every page comes from the README, HINTS and .py files
in the course, and the lesson list comes from the tables in the main README.
"""

import html
import json
import os
import re
import shutil
from pathlib import Path

from markdown_it import MarkdownIt
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = ROOT / "_site"
REPO = os.environ.get("GITHUB_REPOSITORY", "")  # "owner/name", set by GitHub
REPO_URL = f"https://github.com/{REPO}" if REPO else ""

COMMANDS = ("uv ", "cd ", "curl ", "git ", "powershell ", "az ", "cp ")
md = MarkdownIt("commonmark").enable("table")
esc = html.escape


# ---------- code ----------

def code_block(code, info="", title=""):
    """One highlighted block with a label and a copy button."""
    info = info.strip()
    lang = re.split(r"[,\s]", info)[0] or "text"
    code = code.rstrip("\n")
    if not title:
        terminal = lang == "text" and code.startswith(COMMANDS)
        title = {"text": "Terminal" if terminal else "", "python": "Python", "sql": "SQL"}.get(
            lang, lang.upper() if lang in ("json", "toml") else lang.capitalize()
        )
    note = ""
    if "compile_fail" in info:
        note = '<span class="code-note">Broken on purpose</span>'
    body = highlight(code, get_lexer_by_name(lang), HtmlFormatter(nowrap=True))
    return (
        f'<div class="code"><div class="code-bar"><span>{esc(title)}</span>{note}'
        f'<button class="copy" type="button">Copy</button></div>'
        f'<pre tabindex="0"><code>{body}</code></pre></div>\n'
    )


md.add_render_rule("fence", lambda self, t, i, o, e: code_block(t[i].content, t[i].info))


# ---------- markdown ----------

def slug(text):
    text = re.sub(r"[^\w\s-]", "", text.lower())
    return re.sub(r"\s+", "-", text.strip())


def page_for(target):
    """Turns a file in the course into the address of its page."""
    rel = target.relative_to(ROOT)
    parts = rel.parts
    if parts[0] in ("lessons", "projects") and rel.name == "README.md":
        return f"{parts[0]}/{parts[1]}/"
    if str(rel) == "practice/PRACTICE.md":
        return "practice/"
    if parts[0] == "docs":
        return f"guides/{rel.stem.removeprefix('00-')}/"
    if str(rel) in ("README.md", "PROGRESS.md"):
        return ""
    raise SystemExit(f"No page for the link to {rel}")


def render(path, up):
    """Markdown file -> (title, html, list of h2 headings)."""
    text = path.read_text(encoding="utf-8")
    if REPO_URL:
        text = text.replace("<the address of this course>", f"{REPO_URL}.git")
    tokens = md.parse(text)
    title, headings, used = "", [], set()
    keep = []
    i = 0
    while i < len(tokens):
        t = tokens[i]
        if t.type == "heading_open":
            words = "".join(c.content for c in tokens[i + 1].children)
            if t.tag == "h1" and not title:
                title = words  # the template prints the title itself
                i += 3
                continue
            name = slug(words)
            while name in used:
                name += "-1"
            used.add(name)
            t.attrSet("id", name)
            if t.tag == "h2":
                headings.append((name, words))
        for c in t.children or []:
            href = c.attrGet("href") if c.type == "link_open" else None
            if href and not href.startswith(("http", "#")):
                file, _, anchor = href.partition("#")
                url = up + page_for((path.parent / file).resolve())
                c.attrSet("href", (url or "./") + (f"#{anchor}" if anchor else ""))
        keep.append(t)
        i += 1
    body = md.renderer.render(keep, md.options, {})
    body = body.replace("<table>", '<div class="table"><table>').replace("</table>", "</table></div>")
    body = body.replace("[ ] ", '<span class="box" aria-hidden="true"></span>')
    body = body.replace("<li><em>Check yourself:</em>", '<li class="check"><b>Check yourself</b>')
    body = body.replace("<li><em>Stretch:</em>", '<li class="stretch"><b>Stretch</b>')
    body = body.replace("<li><em>Tip:</em>", '<li class="tip"><b>Tip</b>')
    # Practice prompts: the title gets a line of its own
    body = re.sub(r"(<p><strong>\d\. [^<]+</strong>(?: \(<code>\w+</code>\))?)\n", r"\1<br>\n", body)
    body = re.sub(r"(</b>)(\s*)([a-z])", lambda m: m[1] + m[2] + m[3].upper(), body)
    return title, body, headings


def hints(path, up):
    """HINTS.md -> one closed box per exercise, so you only see one at a time."""
    _, body, _ = render(path, up)
    parts = re.split(r"<p><strong>(Exercise \d+)\.</strong>\s*", body)
    out = [parts[0]]
    for name, rest in zip(parts[1::2], parts[2::2]):
        out.append(f"<details class='hint'><summary>{name}</summary><div><p>{rest}</div></details>")
    return "".join(out)


# ---------- the course list, from the README ----------

def read_course():
    parts, current = [], None
    for line in (ROOT / "README.md").read_text(encoding="utf-8").splitlines():
        if m := re.match(r"\*\*(Part \d+): (.+)\*\*$", line):
            current = {"name": m[1], "n": m[1].split()[1], "title": m[2], "items": []}
            parts.append(current)
        elif line.startswith("## "):
            current = None if parts else current
        elif current and (m := re.match(r"\| ?(\d*) ?\| \**\[(.+?)\]\((.+?)/README\.md\)\**(.*?) \| (.*?) ?\|", line)):
            number, title, folder, extra, about = m.groups()
            current["items"].append({
                "kind": "lesson" if number else "project",
                "n": number,
                "title": title.split(": ", 1)[1] if not number else title,
                "label": number.zfill(2) if number else "P" + re.search(r"Project (\d)", title)[1],
                "optional": "optional" in extra,
                "folder": ROOT / folder,
                "url": folder + "/",
                "about": about.replace("`", ""),
            })
    return parts


COURSE = read_course()
ITEMS = [item for part in COURSE for item in part["items"]]
GUIDES = [("stuck", "Stuck?"), ("reading-errors", "Reading errors"), ("cheatsheet", "Cheat sheet"), ("glossary", "Glossary"), ("for-adults", "For parents and teachers")]
START = [("what-are-ai-apps", "What are AI apps?"), ("setup", "Set up your computer")]
SEARCH = []

BOT = """<svg class="bot" viewBox="0 0 120 96" aria-hidden="true"><path d="M60 20V8" stroke="currentColor" stroke-width="6" stroke-linecap="round"/><g fill="currentColor"><circle cx="60" cy="8" r="7"/><rect x="22" y="20" width="76" height="58" rx="18"/><rect x="8" y="38" width="9" height="24" rx="4.5"/><rect x="103" y="38" width="9" height="24" rx="4.5"/><path d="M40 74h22L42 94z"/></g><rect x="32" y="31" width="56" height="34" rx="11" fill="#16172f"/><circle cx="48" cy="45" r="6" fill="#fff"/><circle cx="72" cy="45" r="6" fill="#fff"/><path d="M50 56q10 7 20 0" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/></svg>"""


# ---------- pages ----------

def nav(up, here):
    def link(url, text, label="", kind=""):
        on = ' aria-current="page"' if url == here else ""
        mark = f' data-id="{url}"' if kind else ""
        tag = f'<span class="num">{label}</span>' if label else ""
        return f'<li><a href="{up}{url}"{on}{mark}>{tag}<span>{esc(text)}</span></a></li>'

    rows = ['<ul class="flat">'] + [link(f"guides/{u}/", t) for u, t in START] + ["</ul>"]
    for part in COURSE:
        # Only the part you're in is open, so the list stays short
        here_now = here in [i["url"] for i in part["items"]]
        is_open = " open" if here_now or (part["n"] == "1" and here not in [i["url"] for i in ITEMS]) else ""
        rows.append(f'<details data-part="{part["n"]}"{is_open}><summary><span class="tile">{part["n"]}</span>{esc(part["title"])}<span class="left"></span></summary><ul>')
        rows += [link(i["url"], i["title"], i["label"], i["kind"]) for i in part["items"]]
        rows.append("</ul></details>")
    rows.append('<ul class="flat">' + link("practice/", "Practice prompts"))
    rows += [link(f"guides/{u}/", t) for u, t in GUIDES]
    rows.append("</ul>")
    return "".join(rows)


def write(url, title, main, side="", kind="page", about="", part=""):
    up = "../" * url.count("/") or "./"
    full = "LLM App Teacher" if not url else f"{title} | LLM App Teacher"
    about = about or "Learn to build AI apps from zero: 34 lessons, exercises that check themselves, and real projects."
    github = f'<a class="tool" href="{REPO_URL}">GitHub</a>' if REPO_URL else ""
    links = "".join(
        f'<a class="go-to" href="{up}{u}"' + (' aria-current="page"' if u == url else "") + f">{t}</a>"
        for u, t in [("#course", "Lessons"), ("practice/", "Practice"), ("guides/cheatsheet/", "Cheat sheet"), ("guides/stuck/", "Stuck?")]
    )
    page = f"""<!doctype html>
<html lang="en" data-up="{up}" data-kind="{kind}" data-part="{part}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(about)}">
<meta property="og:title" content="{esc(full)}">
<meta property="og:description" content="{esc(about)}">
<link rel="icon" href="{up}static/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{up}static/style.css">
<script>try{{var t=localStorage.getItem("lat-theme");if(t)document.documentElement.dataset.theme=t}}catch(e){{}}document.documentElement.classList.add("js")</script>
<script src="{up}static/app.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to the lesson</a>
<header class="top">
<button class="tool menu" type="button" aria-expanded="false" aria-controls="nav">Lessons</button>
<a class="brand" href="{up}">{BOT}<span>LLM App Teacher</span></a>
{links}
<button class="tool find" type="button">Search <kbd>/</kbd></button>
{github}
<button class="tool theme" type="button">Dark</button>
</header>
<div class="shell">
<nav id="nav" aria-label="Course">{nav(up, url)}</nav>
<main id="main">{main}</main>
{side}
</div>
<dialog class="search" aria-label="Search"><input type="search" placeholder="Search lessons and topics" aria-label="Search lessons and topics" autocomplete="off"><ul></ul></dialog>
</body>
</html>
"""
    target = OUT / url / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page, encoding="utf-8")


def toc(headings):
    if len(headings) < 3:
        return ""
    rows = "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in headings)
    return f'<aside class="toc" aria-label="On this page"><h2>On this page</h2><ul>{rows}</ul></aside>'


def index(url, title, headings):
    SEARCH.append({"t": title, "u": url, "s": ""})
    skip = {"Run the examples", "Run the example", "Common mistakes", "Your turn", "Build something real"}
    SEARCH.extend({"t": t, "u": f"{url}#{i}", "s": title} for i, t in headings if t not in skip)


def files(folder, names):
    return "".join(
        code_block((folder / n).read_text(encoding="utf-8"), "python" if n.endswith(".py") else "", n) for n in names
    )


def tabs(panels):
    buttons = "".join(
        f'<button role="tab" type="button" id="tab-{i}" aria-controls="{i}">{t}</button>' for i, t, _ in panels
    )
    bodies = "".join(
        f'<section role="tabpanel" id="{i}" aria-labelledby="tab-{i}" class="prose">{b}</section>' for i, _, b in panels
    )
    return f'<div class="tabs" role="tablist" aria-label="Parts of this lesson">{buttons}</div>{bodies}'


def spoiler(text, body):
    return f"<details class='spoiler'><summary>{text}</summary>{body}</details>"


def item_page(k, item):
    folder, url, up = item["folder"], item["url"], "../../"
    title, body, headings = render(folder / "README.md", up)
    title = re.sub(r"^(Lesson|Project) \d+: ", "", title)
    index(url, f"{item['label']} {title}", headings)

    if item["kind"] == "lesson":
        examples = sorted(p.relative_to(folder).as_posix() for p in (folder / "examples").glob("*.py"))
        practice = f'<a href="{up}practice/#lesson-{item["n"]}">practice prompts</a>'
        panels = [
            ("lesson", "Lesson", body),
            ("examples", "Examples", "<p>Run these on your computer, then change something and run them again.</p>" + files(folder, examples)),
            ("exercises", "Exercises", "<p>Open this file in your copy of the course, replace each <code>todo()</code>, and run <code>uv run pytest</code>.</p>" + files(folder, ["exercises.py"])),
            ("hints", "Hints", hints(folder / "HINTS.md", up)),
            ("solutions", "Solutions", "<p>Your answer doesn't have to look like these. If the tests pass, it's right.</p>"
             + spoiler("I've tried the exercises. Show me the solutions.", files(folder, ["solutions.py"]))
             + f"<p>All done? Build something of your own with the {practice}.</p>"),
        ]
    else:
        panels = [
            ("lesson", "The project", body),
            ("starter", "Starter code", "<p>This is where you begin. The steps are marked in the comments.</p>" + files(folder, ["app.py"])),
            ("solutions", "Finished version", "<p>There are many good ways to build this. Here is one.</p>"
             + spoiler("I've built my own. Show me this one.", files(folder, ["solution.py"]))),
        ]

    before = ITEMS[k - 1] if k else None
    after = ITEMS[k + 1] if k + 1 < len(ITEMS) else None
    pager = '<nav class="pager" aria-label="Next and previous">'
    pager += f'<a href="{up}{before["url"]}"><small>Back</small>{esc(before["title"])}</a>' if before else "<span></span>"
    pager += f'<a class="next" href="{up}{after["url"]}"><small>Next</small>{esc(after["title"])}</a>' if after else f'<a class="next" href="{up}practice/#final-challenges"><small>Next</small>Final challenges</a>'
    pager += "</nav>"
    part = next(p for p in COURSE if item in p["items"])
    word = f"Lesson {item['n']} of 34" if item["kind"] == "lesson" else f"Project {item['label'][1:]} of 4"
    if item["optional"]:
        word += ", optional"
    main = f"""<header class="page-head"><p><b>{word}</b> {esc(part['title'])}</p><h1>{esc(title)}</h1></header>
{tabs(panels)}
<div class="finish"><button class="done" type="button" data-id="{url}">Mark as done</button><p>Saved in this browser only.</p></div>
{pager}"""
    write(url, title, main, toc(headings), "item", f"{word}: {item['about'] or title}", part["n"])


def simple_page(url, path):
    up = "../" * url.count("/")
    title, body, headings = render(path, up)
    index(url, title, headings)
    write(url, title, f'<header class="page-head"><h1>{esc(title)}</h1></header><div class="prose">{body}</div>', toc(headings))


TOKENS = ["Learn", "to", "build", "AI", "apps", ",", "one", "token", "at", "a", "time", "."]
COLORS = ["#fff", "var(--pink)", "var(--sky)", "var(--mint)", "var(--lilac)", "var(--orange)"]
AFTER = {  # what you can do when you finish a part
    "1": "Read and write Python, even if you've never coded before.",
    "2": "Explain how a model writes, what it costs, and call one yourself.",
    "3": "Build a chatbot that follows your rules and stays safe.",
    "4": "Search by meaning, with a vector database on your own computer.",
    "5": "Get answers from your own documents, with sources.",
    "6": "Ask a database questions in plain English, safely.",
    "7": "Give a model tools, and stay in control of what it does.",
}


def home():
    rows = ""
    for part in COURSE:
        rows += (
            f'<section class="part" data-part="{part["n"]}"><header><div class="in"><h2><span>{part["name"]}</span>'
            f'{esc(part["title"])}</h2><p>{AFTER[part["n"]]}</p></div></header><ol>'
        )
        for i in part["items"]:
            rows += (
                f'<li class="{i["kind"]}"><a href="{i["url"]}" data-id="{i["url"]}"><span class="num">{i["label"]}</span>'
                f'<span class="what"><b>{esc(("Project: " if i["kind"] == "project" else "") + i["title"])}</b>'
                f'<small>{esc(i["about"])}</small></span><span class="state"></span></a></li>'
            )
        rows += "</ol></section>"
    headline = " ".join(f'<span style="--t:{COLORS[k % len(COLORS)]}">{t}</span>' for k, t in enumerate(TOKENS))
    headline = headline.replace("</span> <span", "</span><wbr> <span")
    main = f"""<div class="hero"><div class="wrap">
<div class="pitch"><h1 aria-label="Learn to build AI apps, one token at a time.">{headline}</h1>
<p>34 lessons and 4 projects take you from your first line of Python to an agent with its own tools. It's free, it works offline, and you don't need to know how to code.</p>
<p class="actions"><a class="go" href="{ITEMS[0]['url']}">Start lesson 1</a><a class="alt" href="guides/what-are-ai-apps/">What are AI apps?</a></p></div>
<div class="play">{BOT}<h2>Be the language model</h2><p>A model picks the next word again and again. Now you do it.</p>
<div class="said" aria-live="polite"></div><div class="picks"></div>
<div class="row"><button type="button" class="auto">Let it write</button><button type="button" class="again">Start over</button></div></div>
</div></div>
<div class="course wrap" id="course"><div class="tally"><h2>Your course</h2><p><b id="count">0</b> of {len(ITEMS)} done</p><progress max="{len(ITEMS)}" value="0" aria-label="Course progress"></progress></div>
{rows}</div>
<div class="more wrap"><a href="guides/setup/"><b>Set up your computer</b>Install the tools and download the course. You do this once.</a>
<a href="practice/"><b>Practice prompts</b>Real problems to solve with your own programs.</a>
<a href="guides/for-adults/"><b>For parents and teachers</b>Costs, accounts and safety.</a></div>"""
    write("", "LLM App Teacher", main, kind="home")


def main():
    lessons = sum(i["kind"] == "lesson" for i in ITEMS)
    assert (lessons, len(ITEMS)) == (34, 38), "The tables in README.md have changed shape"
    shutil.copytree(SITE / "static", OUT / "static", dirs_exist_ok=True)
    icon = BOT.replace('class="bot" ', 'xmlns="http://www.w3.org/2000/svg" ').replace("currentColor", "#2f4be0")
    (OUT / "static/icon.svg").write_text(icon, encoding="utf-8")
    home()
    for k, item in enumerate(ITEMS):
        item_page(k, item)
    simple_page("practice/", ROOT / "practice/PRACTICE.md")
    for name in [u for u, _ in START + GUIDES]:
        file = ROOT / "docs" / ("00-setup.md" if name == "setup" else f"{name}.md")
        simple_page(f"guides/{name}/", file)
    (OUT / "static/search.json").write_text(json.dumps(SEARCH, ensure_ascii=False), encoding="utf-8")
    print(f"Built {len(list(OUT.rglob('index.html')))} pages in {OUT}")


if __name__ == "__main__":
    main()
