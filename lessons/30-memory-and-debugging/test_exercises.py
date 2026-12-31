import json

CHAT = [{"role": "user", "content": str(n)} for n in range(6)]
LOG = [
    json.dumps({"input_tokens": 10, "output_tokens": 5, "tools_asked_for": [{"name": "search", "args": {}}]}),
    json.dumps({"input_tokens": 1, "output_tokens": 2, "tools_asked_for": []}),
    json.dumps({"input_tokens": 0, "output_tokens": 0, "tools_asked_for": [{"name": "search"}, {"name": "add"}]}),
]


def test_ex1(my):
    first, old, new = my.ex1_split(CHAT, 2)
    assert (first, old, new) == (CHAT[0], CHAT[1:4], CHAT[4:])


def test_ex2(my):
    small = my.ex2_shrink(CHAT, 2, lambda old: f"{len(old)} messages")
    assert small == [CHAT[0], {"role": "user", "content": "Summary: 3 messages"}, CHAT[4], CHAT[5]]
    assert my.ex2_shrink(CHAT[:3], 2, lambda old: "x") == CHAT[:3]


def test_ex3(my, tmp_path):
    file = tmp_path / "notes.txt"
    my.ex3_save_note(file, "likes otters")
    my.ex3_save_note(file, "no nuts")
    assert file.read_text(encoding="utf-8") == "likes otters\nno nuts\n"


def test_ex4(my, tmp_path):
    file = tmp_path / "notes.txt"
    assert my.ex4_read_notes(file) == []
    file.write_text("one\ntwo\n", encoding="utf-8")
    assert my.ex4_read_notes(file) == ["one", "two"]


def test_ex5(my):
    assert my.ex5_total_tokens(LOG) == 18


def test_ex6(my):
    assert my.ex6_tool_counts(LOG) == {"search": 2, "add": 1}
