def test_ex1(my):
    text = "# my settings\nAI_PROVIDER=openai\n\nAI_BASE_URL=https://x.com/?a=b"
    assert my.ex1_read_settings(text) == {"AI_PROVIDER": "openai", "AI_BASE_URL": "https://x.com/?a=b"}


def test_ex2(my):
    assert my.ex2_hide_key("sk-very-secret") == "sk-***"


def test_ex3(my):
    assert my.ex3_build_request("tiny", "Hi") == {
        "model": "tiny",
        "messages": [{"role": "user", "content": "Hi"}],
    }


def test_ex4(my):
    assert my.ex4_read_response({"choices": [{"message": {"role": "assistant", "content": "Hi!"}}]}) == "Hi!"


def test_ex5(my):
    answers = [my.ex5_explain_error(code) for code in (401, 429, 500, 503, 418)]
    assert answers == ["check your key", "slow down", "try again later", "try again later", "unknown"]
