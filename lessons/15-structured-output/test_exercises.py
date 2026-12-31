def test_ex1(my):
    assert my.ex1_read('{"a": 1}') == {"a": 1}
    assert my.ex1_read("Sure! Here you go") is None


def test_ex2(my):
    assert my.ex2_schema(["day", "place"]) == {
        "type": "object",
        "properties": {"day": {"type": "string"}, "place": {"type": "string"}},
        "required": ["day", "place"],
        "additionalProperties": False,
    }


def test_ex3(my):
    assert my.ex3_missing({"day": "Friday"}, ["day", "place"]) == ["place"]
    assert my.ex3_missing({"day": "Friday"}, ["day"]) == []


def test_ex4(my):
    assert my.ex4_cut_out('Sure! {"a": {"b": 1}} Hope that helps!') == '{"a": {"b": 1}}'


def test_ex5(my):
    answers = iter(["oops", '{"day": "Monday"}', '{"day": "Monday", "place": "gym"}'])
    result = my.ex5_ask_for_json(lambda q: next(answers), "When?", ["day", "place"])
    assert result == {"day": "Monday", "place": "gym"}
    assert my.ex5_ask_for_json(lambda q: "oops", "When?", ["day"]) is None
