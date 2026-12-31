"""Checks the course itself: the toolkit, the data and the projects. Students don't need this.

    uv run pytest tests
"""

import shutil

import pytest
from streamlit.testing.v1 import AppTest

from aikit import ask, chat, config, index, mcp_tools
from aikit.agent import Tool, run_agent
from aikit.database import build, run_sql

PROJECTS = config.ROOT / "projects"


@pytest.fixture(autouse=True)
def own_storage(tmp_path, monkeypatch):
    """Never touch the student's own chats, notes and vectors."""
    monkeypatch.setattr(index.search, "__defaults__", (3, tmp_path / "chroma"))
    monkeypatch.setattr(config, "ROOT", tmp_path)  # the projects save below ROOT


def app(name, file="solution.py"):
    page = AppTest.from_file(str(PROJECTS / name / file), default_timeout=30).run()
    assert not page.exception
    return page


def texts(page):
    return " ".join(item.value for item in page.markdown)


@pytest.mark.parametrize("name", sorted(p.name for p in PROJECTS.iterdir() if p.is_dir()))
def test_starter_opens(name):
    app(name, "app.py")


def test_chatbot(tmp_path):
    page = app("01-chatbot")
    page.chat_input[0].set_value("My name is Ana. Write to a@b.com").run()
    page.chat_input[0].set_value("What is my name?").run()
    assert not page.exception
    assert "Your name is Ana" in texts(page)
    assert "a@b.com" not in texts(page)
    assert len(list((tmp_path / "storage/chats").glob("*.json"))) == 1


def test_documents():
    page = app("02-ask-my-documents")
    page.chat_input[0].set_value("What day does Robotics Club meet?").run()
    assert not page.exception
    assert "Tuesday" in texts(page) and "[clubs.md]" in texts(page)


def test_database():
    page = app("03-ask-my-database")
    page.chat_input[0].set_value("Which club has the most members?").run()
    assert not page.exception
    assert page.dataframe[0].value.iloc[0].tolist() == ["Robotics Club", 14]


def test_agent_asks_before_saving(tmp_path):
    page = app("04-school-agent")
    page.chat_input[0].set_value("When does Art Club meet? And remember to bring paint").run()
    assert not page.exception
    assert "Monday" in texts(page)
    notes = tmp_path / "storage/notes.txt"
    assert not notes.exists()
    next(button for button in page.button if button.label == "Save").click().run()
    assert notes.read_text(encoding="utf-8") == "to bring paint\n"


def test_index_is_idempotent(tmp_path):
    docs = tmp_path / "docs"
    shutil.copytree(index.DOCS, docs)
    first = index.index(docs, tmp_path / "store")
    count = index.collection(tmp_path / "store").count()
    assert first["added"] == 8
    assert index.index(docs, tmp_path / "store") == {"added": 0, "updated": 0, "skipped": 8, "removed": 0}
    (docs / "lunch.md").write_text("# Lunch\n\nNo lunch.", encoding="utf-8")
    (docs / "sports.md").unlink()
    assert index.index(docs, tmp_path / "store") == {"added": 0, "updated": 1, "skipped": 6, "removed": 1}
    assert index.collection(tmp_path / "store").count() < count


@pytest.mark.parametrize("sql", ["DROP TABLE books", "DELETE FROM books", "ATTACH 'x.db' AS x", "SELECT 1; SELECT 2"])
def test_database_is_read_only(sql):
    with pytest.raises(Exception):
        run_sql(sql)
    assert run_sql("SELECT COUNT(*) FROM books")[1] == [(12,)]


def test_database_build_is_repeatable(tmp_path):
    first = build(tmp_path / "a.db").read_bytes()
    assert build(tmp_path / "a.db").read_bytes() == first


def test_agent_survives_a_broken_tool():
    def broken(city):
        raise ConnectionError("no internet")

    schema = {"type": "object", "properties": {"city": {"type": "string"}}, "required": ["city"]}
    messages = [{"role": "user", "content": "What is the weather in Oslo?"}]
    assert "no internet" in run_agent(messages, [Tool("get_weather", "Weather", schema, broken)]).text


def test_mcp_server():
    tools = {tool.name: tool for tool in mcp_tools.mcp_tools(mcp_tools.SCHOOL_SERVER)}
    assert "Thursday" in tools["club_info"].run(name="chess")
    assert tools["days_until"].run(day="not a date").startswith("Error")


def test_practice_model():
    assert "Paris" in ask("What is the capital of France?")
    assert chat([{"role": "user", "content": "Tell me a story"}], max_tokens=5).finish_reason == "length"


def test_entra_token_only_goes_to_microsoft(monkeypatch):
    monkeypatch.setenv("AI_PROVIDER", "openai")
    monkeypatch.setenv("AI_AUTH", "entra")
    with pytest.raises(config.SetupError):
        config.credentials()
