import hashlib


def code(text):
    return hashlib.sha256(text.encode()).hexdigest()[:8]


def test_ex1(my):
    assert my.ex1_fingerprint("hello") == "2cf24dba"


def test_ex2(my):
    stored = {"a.md": code("same")}
    assert my.ex2_needs_work("a.md", "same", stored) is False
    assert my.ex2_needs_work("a.md", "changed", stored) is True
    assert my.ex2_needs_work("new.md", "same", stored) is True


def test_ex3(my):
    assert my.ex3_gone({"a": "x"}, {"c": "1", "a": "2", "b": "3"}) == ["b", "c"]


def test_ex4(my):
    assert my.ex4_extra_ids("a.md", 4, 2) == ["a.md#2", "a.md#3"]
    assert my.ex4_extra_ids("a.md", 2, 4) == []


def test_ex5(my):
    files, stored, embedded = {"a": "one", "b": "two"}, {}, []
    assert my.ex5_sync(files, stored, embedded.append) == 2
    assert my.ex5_sync(files, stored, embedded.append) == 0, "The second run must do nothing"
    files["a"] = "ONE"
    del files["b"]
    assert my.ex5_sync(files, stored, embedded.append) == 1
    assert stored == {"a": code("ONE")}
    assert embedded == ["a", "b", "a"]
