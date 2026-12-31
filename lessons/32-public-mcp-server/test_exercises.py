def test_ex1(my):
    assert my.ex1_is_web("https://learn.microsoft.com/api/mcp") is True
    assert my.ex1_is_web("my_server.py") is False


def test_ex2(my):
    assert my.ex2_allowed(["read", "delete"], ["read"]) == ["read"]
    assert my.ex2_allowed(["read", "delete"], None) == ["read", "delete"]


def test_ex3(my):
    assert my.ex3_shorten("abcdef", 3) == "abc... [cut]"
    assert my.ex3_shorten("abc", 3) == "abc"


def test_ex4(my):
    results = [{"title": "Lists", "contentUrl": "https://x/1"}, {"title": "Loops", "contentUrl": "https://x/2"}]
    assert my.ex4_titles(results, 1) == ["Lists (https://x/1)"]


def test_ex5(my):
    def load(server):
        if server == "broken":
            raise ConnectionError
        return [f"{server}-1", f"{server}-2"]

    assert my.ex5_load_all(["a", "broken", "b"], load) == (["a-1", "a-2", "b-1", "b-2"], ["broken"])
