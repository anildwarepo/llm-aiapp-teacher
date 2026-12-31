def test_ex1(my):
    assert my.ex1_needs_ok("send_email") is True
    assert my.ex1_needs_ok("delete_file") is True
    assert my.ex1_needs_ok("buy_ticket") is True
    assert my.ex1_needs_ok("search_docs") is False


def test_ex2(my):
    assert my.ex2_too_dangerous(True, True, True) is True
    assert my.ex2_too_dangerous(True, True, False) is False


def test_ex3(my):
    done = []

    def action():
        done.append(1)
        return "ok"

    assert my.ex3_run_with_ok("send_email", action, lambda name: False) == "Stopped"
    assert done == [], "The action must not run without an OK"
    assert my.ex3_run_with_ok("send_email", action, lambda name: True) == "ok"
    assert my.ex3_run_with_ok("search", action, lambda name: False) == "ok"


def test_ex4(my, tmp_path):
    notes = tmp_path / "notes"
    notes.mkdir()
    (notes / "todo.txt").write_text("homework")
    (tmp_path / "secret.txt").write_text("my key")
    assert my.ex4_read_fenced(notes, "todo.txt") == "homework"
    assert my.ex4_read_fenced(notes, "../secret.txt") == "Not allowed"
    assert my.ex4_read_fenced(notes, str(tmp_path / "secret.txt")) == "Not allowed"
    assert my.ex4_read_fenced(notes, "missing.txt") == "Not allowed"


def test_ex5(my):
    assert my.ex5_budget([2, 3, 4], 5) == 2
    assert my.ex5_budget([6, 1], 5) == 0
    assert my.ex5_budget([], 5) == 0
