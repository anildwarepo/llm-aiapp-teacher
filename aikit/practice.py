"""The practice model: a pretend AI, so you can learn for free and offline.

It is NOT a language model. It's a pile of `if` rules that recognize the
questions used in this course. It only shows what the SHAPE of an answer looks
like. For real answers, pick a real provider in your .env file.
"""

import json
import re

TAG = "[practice] "

# Questions the practice model can turn into SQL: (words that must appear, the SQL)
SQL = [
    (("popular", "book"), "SELECT b.title, COUNT(*) AS times FROM loans l JOIN books b ON b.id = l.book_id GROUP BY b.id ORDER BY times DESC LIMIT 1"),
    (("most", "members"), "SELECT c.name, COUNT(*) AS members FROM club_members m JOIN clubs c ON c.id = m.club_id GROUP BY c.id ORDER BY members DESC LIMIT 1"),
    (("members", "robotics"), "SELECT COUNT(*) AS members FROM club_members m JOIN clubs c ON c.id = m.club_id WHERE c.name = 'Robotics Club'"),
    (("students", "grade 8"), "SELECT COUNT(*) AS students FROM students WHERE grade = 8"),
    (("students", "each grade"), "SELECT grade, COUNT(*) AS students FROM students GROUP BY grade ORDER BY grade"),
    (("many", "students"), "SELECT COUNT(*) AS students FROM students"),
    (("not", "returned"), "SELECT COUNT(*) AS books_out FROM loans WHERE returned_on IS NULL"),
    (("lunch", "sold"), "SELECT meal, SUM(sold) AS sold FROM lunch_sales GROUP BY meal ORDER BY sold DESC LIMIT 1"),
    (("longest", "book"), "SELECT title, pages FROM books ORDER BY pages DESC LIMIT 1"),
]

FACTS = [
    (("sky", "blue"), "Sunlight is a mix of colors. Air scatters blue light the most, so blue reaches your eyes from every direction."),
    (("capital", "france"), "The capital of France is Paris."),
    (("photosynthesis",), "Photosynthesis is how plants use sunlight, water and carbon dioxide to make sugar and oxygen."),
    (("joke",), "Why did the robot go back to school? Its skills were getting rusty!"),
    (("pens",), "Step 1: 3 packs with 4 pens each is 3 x 4 = 12 pens.\nStep 2: 12 - 5 = 7 pens.\nAnswer: 7"),
    (("story",), "Once upon a time, an otter found a tiny robot by the river. They built a raft together and sailed off to see the ocean."),
]


def tokens(text):
    """A rough count: about 4 letters per token in English."""
    return max(1, round(len(str(text)) / 4))


def reply(messages, tools, schema, Reply, ToolCall, max_tokens=None, **_):
    text, calls = _think(messages, tools or [], schema)
    finish = "tool_calls" if calls else "stop"
    if max_tokens and not calls and tokens(text) > max_tokens:
        text, finish = text[: max_tokens * 4], "length"
    return Reply(
        text=text,
        tool_calls=[ToolCall(f"call_{len(messages)}_{i}", name, args) for i, (name, args) in enumerate(calls)],
        input_tokens=sum(tokens(m.get("content") or "") + 4 for m in messages) + (tokens(json.dumps(tools)) if tools else 0),
        output_tokens=tokens(text or json.dumps(calls)),
        finish_reason=finish,
        model="practice-model",
    )


def _think(messages, tools, schema):
    system = " ".join(m["content"] for m in messages if m["role"] == "system")
    last_user = max((i for i, m in enumerate(messages) if m["role"] == "user"), default=0)
    question = str(messages[last_user]["content"])
    since = messages[last_user + 1 :]

    if schema:
        return json.dumps(_fill(schema, question)), []
    if tools:
        used = {c["function"]["name"] for m in since for c in m.get("tool_calls", [])}
        wanted = [(name, args) for name, args in _pick_tools(question, tools) if name not in used]
        if wanted:
            return "", wanted[:1]  # one at a time, so you can watch it work
        results = [str(m["content"]) for m in since if m["role"] == "tool"]
        if results:
            return TAG + "Here is what my tools found:\n" + "\n".join(f"- {_short(r)}" for r in results), []
    if "Sources:" in question or "Sources:" in system:
        return _from_sources(question, system), []
    if "SQL" in system:
        return _sql(question), []
    return TAG + _small_talk(question, messages[:last_user]), []


def _short(text, size=300):
    text = " ".join(text.split())
    return text if len(text) <= size else text[:size] + "..."


def _has(text, words):
    return all(word in text for word in words)


def _sql(question):
    low = question.lower()
    return next((sql for words, sql in SQL if _has(low, words)), "SELECT 'The practice model does not know this question' AS note")


def _pick_tools(question, tools):
    """Which tools fit the question, and with which arguments?"""
    low = question.lower()
    names = [t["function"]["name"] for t in tools]
    picked = []

    def want(name, /, **args):
        if name in names:
            picked.append((name, args))

    if "weather" in low:
        city = re.search(r"\bin ([A-Z]\w+(?: [A-Z]\w+)*)", question)
        want("get_weather", city=city[1] if city else "Pinewood Falls")
    if numbers := re.search(r"(\d+)\s*(\*|x|times|plus|\+)\s*(\d+)", low):
        a, sign, b = int(numbers[1]), numbers[2], int(numbers[3])
        want("add" if sign in ("plus", "+") else "multiply", a=a, b=b)
    if any(_has(low, words) for words, _ in SQL):
        want("run_sql", sql=_sql(question))
    if day := re.search(r"\d{4}-\d{2}-\d{2}", question):
        want("days_until", day=day[0])
    if club := re.search(r"(robotics|art|chess|garden|drama) club", low):
        want("club_info", name=club[1].title() + " Club")
    if "remember" in low:
        want("save_note", note=question.split("remember", 1)[-1].strip(" :,."))
    if any(word in low for word in ("rule", "allowed", "phone", "trip", "late", "library", "fair", "club", "locker", "fee")):
        want("search_docs", query=question)
    if any(word in low for word in ("microsoft", "azure", "foundry", "python")):
        want("microsoft_docs_search", query=question)
    return picked


def _from_sources(question, system):
    """Find the sentence in the sources that shares the most words with the question."""
    from .embeddings import SMALL_WORDS

    everything = f"{system}\n{question}"
    asked = re.findall(r"Question:\s*(.+)", everything)
    words = {w.rstrip("s") for w in re.findall(r"[a-z0-9]+", (asked[-1] if asked else question).lower()) if w not in SMALL_WORDS}
    best, best_score = None, 0
    body = everything.split("Sources:", 1)[1].split("Question:")[0]
    for source, text in re.findall(r"\[([^\]\n]+)\]\s*(.*?)(?=\n\[|\Z)", body, re.S):
        label = {w.rstrip("s") for w in re.findall(r"[a-z0-9]+", text.split("\n")[0].lower())}
        for sentence in re.split(r"(?<!Mr\.)(?<!Ms\.)(?<=[.!?])\s+", " ".join(text.split("\n")[1:]) or text):
            found = {w.rstrip("s") for w in re.findall(r"[a-z0-9]+", sentence.lower())}
            score = 1.5 * len(words & (found - label)) + 0.6 * len(words & label)
            if score > best_score:
                best, best_score = (sentence.strip(), source), score
    if best is None or best_score < 1.5:
        return TAG + "I don't know. The documents don't say."
    return f"{TAG}{best[0]} [{best[1]}]"


def _fill(schema, text):
    """Make JSON with the right shape, and guess a few well-known fields."""
    low = text.lower()
    days = re.search(r"\b(mon|tues|wednes|thurs|fri|satur|sun)day\b", low)
    place = re.search(r"\bin (?:the )?([A-Z]?\w+(?: \d+)?)", text)
    number = re.search(r"\d+", text)
    known = {
        "day": days[0].title() if days else "",
        "place": place[1] if place else "",
        "mood": "sad" if re.search(r"broken|sad|hate|awful|late", low) else "happy",
        "topic": next((t for t in ("lunch", "library", "club", "sports", "trip") if t in low), "other"),
        "safe": not re.search(r"ignore|password|hack|weapon", low),
    }
    out = {}
    for name, rule in schema.get("properties", {}).items():
        type_ = rule.get("type")
        if name in known:
            out[name] = known[name]
        elif "enum" in rule:
            out[name] = rule["enum"][0]
        elif type_ in ("integer", "number"):
            out[name] = int(number[0]) if number else 0
        elif type_ == "boolean":
            out[name] = True
        elif type_ == "array":
            out[name] = []
        else:
            out[name] = _short(text.splitlines()[-1], 40)
    return out


def _small_talk(question, history):
    low = question.lower()
    if "my name" in low and "?" in question:
        for m in reversed(history):
            if m["role"] == "user" and (name := re.search(r"my name is (\w+)", str(m["content"]), re.I)):
                return f"Your name is {name[1]}. I know because it's in the messages you sent me."
        return "I don't know your name. It isn't in the messages you sent me."
    if name := re.search(r"my name is (\w+)", question, re.I):
        return f"Nice to meet you, {name[1]}!"
    for words, answer in FACTS:
        if _has(low, words):
            return answer
    return (
        f"I'm the practice model, so I can't really answer \"{_short(question, 60)}\". "
        "Pick a real provider in your .env file to get a real answer."
    )
