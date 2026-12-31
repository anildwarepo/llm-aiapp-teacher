def test_ex1(my):
    assert my.ex1_by_length("abcdefgh", 3) == ["abc", "def", "gh"]


def test_ex2(my):
    assert my.ex2_paragraphs("One.\n\n\n\n Two. \n\nThree.") == ["One.", "Two.", "Three."]


def test_ex3(my):
    assert my.ex3_overlap(list("abcde"), 3, 1) == [["a", "b", "c"], ["c", "d", "e"]]
    assert my.ex3_overlap(list("abcdef"), 3, 1) == [["a", "b", "c"], ["c", "d", "e"], ["e", "f"]]
    assert my.ex3_overlap(list("ab"), 3, 1) == [["a", "b"]]


def test_ex4(my):
    assert my.ex4_label("Clubs", "Art", "On Mondays.") == "Clubs: Art\nOn Mondays."


def test_ex5(my):
    text = "# Clubs\nWelcome!\n\n## Art\nOn Mondays.\nBring paint.\n\n## Chess\n\nOn Thursdays."
    assert my.ex5_sections(text) == {"Art": "On Mondays. Bring paint.", "Chess": "On Thursdays."}
