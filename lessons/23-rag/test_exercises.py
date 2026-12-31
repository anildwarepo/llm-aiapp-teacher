from aikit import ask

HITS = [
    {"source": "clubs.md", "text": "Clubs: Art\nArt Club meets on Mondays.", "score": 0.8},
    {"source": "lunch.md", "text": "Lunch: Menu\nFriday is pizza day.", "score": 0.4},
    {"source": "clubs.md", "text": "Clubs: Chess\nChess Club meets on Thursdays.", "score": 0.3},
]


def test_ex1(my):
    assert my.ex1_format_source({"source": "a.md", "text": "Hello"}) == "[a.md] Hello"


def test_ex2(my):
    hits = [{"source": "a", "text": "one"}, {"source": "b", "text": "two"}]
    assert my.ex2_prompt("Why?", hits) == "Sources:\n[a] one\n\n[b] two\n\nQuestion: Why?"


def test_ex3(my):
    answer = my.ex3_answer("When does Art Club meet?", lambda q: HITS, ask)
    assert "Mondays" in answer and "[clubs.md]" in answer

    def never(prompt):
        raise AssertionError("Don't call the model when the search found nothing good")

    assert my.ex3_answer("Hm?", lambda q: [], never) == "I don't know."
    assert my.ex3_answer("Hm?", lambda q: [{"source": "a", "text": "b", "score": 0.1}], never) == "I don't know."


def test_ex4(my):
    assert my.ex4_unique_sources(HITS) == ["clubs.md", "lunch.md"]


def test_ex5(my):
    assert my.ex5_fake_sources("Mondays [clubs.md], says [secret.md].", HITS) == ["secret.md"]
    assert my.ex5_fake_sources("No sources here.", HITS) == []
