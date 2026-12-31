# LESSON 25 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_all_students():
    """Exercise 1: SQL for the name and grade of every student."""
    return "SELECT name, grade FROM students"


def ex2_mysteries():
    """Exercise 2: SQL for the titles of all books with the genre Mystery."""
    return "SELECT title FROM books WHERE genre = 'Mystery'"


def ex3_shortest():
    """Exercise 3: SQL for the title of the shortest book. Just one row."""
    return "SELECT title FROM books ORDER BY pages LIMIT 1"


def ex4_per_grade():
    """Exercise 4: SQL for each grade and its number of students, lowest grade first."""
    return "SELECT grade, COUNT(*) FROM students GROUP BY grade ORDER BY grade"


def ex5_still_out():
    """Exercise 5: SQL for the titles of the books that aren't returned yet,
    in alphabetical order. You need loans and books."""
    return """
        SELECT books.title
        FROM loans
        JOIN books ON books.id = loans.book_id
        WHERE loans.returned_on IS NULL
        ORDER BY books.title
    """


def ex6_club_sizes():
    """Exercise 6 (challenge): SQL for the name and number of members of every club
    with more than 8 members, biggest first. (A filter on groups is called HAVING.
    It goes after GROUP BY.)"""
    return """
        SELECT clubs.name, COUNT(*) AS members
        FROM club_members
        JOIN clubs ON clubs.id = club_members.club_id
        GROUP BY clubs.id
        HAVING members > 8
        ORDER BY members DESC
    """
