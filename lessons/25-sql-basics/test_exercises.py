from aikit.database import run_sql


def rows(sql):
    return run_sql(sql)[1]


def test_ex1(my):
    result = rows(my.ex1_all_students())
    assert len(result) == 36
    assert result[0] == ("Ana", 6)


def test_ex2(my):
    assert sorted(rows(my.ex2_mysteries())) == [("Ravens and Riddles",), ("The Last Lighthouse",)]


def test_ex3(my):
    assert rows(my.ex3_shortest()) == [("Why Cats Land on Their Feet",)]


def test_ex4(my):
    assert rows(my.ex4_per_grade()) == [(6, 12), (7, 12), (8, 12)]


def test_ex5(my):
    everything = rows("SELECT title FROM books JOIN loans ON books.id = book_id WHERE returned_on IS NULL")
    assert rows(my.ex5_still_out()) == sorted(everything)


def test_ex6(my):
    assert rows(my.ex6_club_sizes()) == [("Robotics Club", 14), ("Drama Club", 11), ("Art Club", 9)]
