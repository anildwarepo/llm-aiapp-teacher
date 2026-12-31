from aikit.database import run_sql


def show(title, sql):
    print(f"\n{title}\n  {sql}")
    columns, rows = run_sql(sql)
    print("  ->", " | ".join(columns))
    for row in rows:
        print("    ", " | ".join(str(value) for value in row))


show("All clubs", "SELECT name, day, room FROM clubs")
show("The 3 longest books", "SELECT title, pages FROM books ORDER BY pages DESC LIMIT 3")
show("Books in each genre", "SELECT genre, COUNT(*) AS books FROM books GROUP BY genre ORDER BY books DESC")
show("Money from lunch", "SELECT meal, SUM(sold * price) AS dollars FROM lunch_sales GROUP BY meal")

# TRY IT: show only the clubs that cost money.
