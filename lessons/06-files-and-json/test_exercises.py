import json


def test_ex1(my):
    assert json.loads(my.ex1_to_json({"a": [1, 2]})) == {"a": [1, 2]}


def test_ex2(my):
    assert my.ex2_name_from_json('{"name": "Ana", "age": 13}') == "Ana"


def test_ex3(my, tmp_path):
    assert my.ex3_save(tmp_path / "a.txt", "héllo") == "héllo"
    assert (tmp_path / "a.txt").read_text(encoding="utf-8") == "héllo"


def test_ex4(my, tmp_path):
    (tmp_path / "a.txt").write_text("one two\nthree")
    assert my.ex4_word_count(tmp_path / "a.txt") == 3


def test_ex5(my):
    assert my.ex5_total(["item,price", "pen,2", "book,12"]) == 14


def test_ex6(my, tmp_path):
    file = tmp_path / "chat.json"
    my.ex6_add_message(file, "user", "Hi")
    both = my.ex6_add_message(file, "assistant", "Hello")
    assert both == [{"role": "user", "content": "Hi"}, {"role": "assistant", "content": "Hello"}]
    assert json.loads(file.read_text(encoding="utf-8")) == both
