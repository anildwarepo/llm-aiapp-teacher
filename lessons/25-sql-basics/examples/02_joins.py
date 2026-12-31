from aikit.database import run_sql

sql = """
SELECT students.name, books.title, loans.borrowed_on
FROM loans
JOIN students ON students.id = loans.student_id
JOIN books ON books.id = loans.book_id
WHERE loans.returned_on IS NULL
ORDER BY loans.borrowed_on
"""
columns, rows = run_sql(sql)
print("Books that are still out:")
for name, title, day in rows:
    print(f"  {name} has '{title}' since {day}")

sql = """
SELECT clubs.name, COUNT(*) AS members
FROM club_members
JOIN clubs ON clubs.id = club_members.club_id
GROUP BY clubs.id
ORDER BY members DESC
"""
print("\nMembers in each club:")
for name, members in run_sql(sql)[1]:
    print(f"  {name:<15}{'*' * members} {members}")

# TRY IT: show the names of everyone in the Chess Club. You need three tables.
