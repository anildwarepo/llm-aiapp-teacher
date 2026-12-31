from aikit import chat

WEATHER = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "The weather in a city.",
        "parameters": {"type": "object", "properties": {"city": {"type": "string"}}, "required": ["city"]},
    },
}


def test_ex1(my):
    assert my.ex1_describe("get_weather", "The weather in a city.", ["city"]) == WEATHER


def test_ex2(my):
    functions = {"add": lambda a, b: a + b}
    assert my.ex2_run(functions, "add", {"a": 2, "b": 3}) == 5
    assert my.ex2_run(functions, "delete_everything", {}) == "Error: unknown tool"


def test_ex3(my):
    assert my.ex3_result_message("c1", 42) == {"role": "tool", "tool_call_id": "c1", "content": "42"}


def test_ex4(my):
    assert my.ex4_days_between("2027-03-01", "2027-03-12") == 11


def test_ex5(my):
    cities = []

    def get_weather(city):
        cities.append(city)
        return "3 degrees, snow"

    answer = my.ex5_ask_with_tools("What is the weather in Oslo?", [WEATHER], {"get_weather": get_weather}, chat)
    assert cities == ["Oslo"]
    assert "snow" in answer
    assert "rusty" in my.ex5_ask_with_tools("Tell me a joke.", [WEATHER], {}, chat)
