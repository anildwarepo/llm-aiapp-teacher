# Hints for Lesson 25

**Exercise 1.** `SELECT ..., ... FROM ...`. Give it back as text.

**Exercise 2.** `WHERE genre = '...'` with single quotes.

**Exercise 3.** Sort by pages (low to high is normal), then `LIMIT 1`.

**Exercise 4.** `GROUP BY grade` and `COUNT(*)`.

**Exercise 5.** Join `books` to `loans` with `books.id = loans.book_id`. Use `IS NULL`.

**Exercise 6.** Join, group by `clubs.id`, then `HAVING COUNT(*) > 8`, then sort.
