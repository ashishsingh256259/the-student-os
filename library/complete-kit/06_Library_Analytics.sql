-- Run in a NEW empty SQLite database. All records are fictional.
PRAGMA foreign_keys = ON;
CREATE TABLE books(id INTEGER PRIMARY KEY, title TEXT NOT NULL, category TEXT NOT NULL);
CREATE TABLE loans(id INTEGER PRIMARY KEY, book_id INTEGER NOT NULL REFERENCES books(id), due TEXT NOT NULL, returned TEXT);
INSERT INTO books VALUES (1,'Data Structures','CS'),(2,'Statistics','Math'),(3,'Networks','CS');
INSERT INTO loans VALUES (1,1,'2026-12-01',NULL),(2,1,'2026-12-03','2026-12-02'),(3,2,'2026-12-10',NULL);
-- Expected: Data Structures 2, Statistics 1, Networks 0.
SELECT b.title, COUNT(l.id) AS loan_count FROM books b LEFT JOIN loans l ON b.id=l.book_id GROUP BY b.id ORDER BY loan_count DESC,b.id;
-- Expected: one overdue loan as of the fictional reference date.
SELECT l.id,b.title,l.due FROM loans l JOIN books b ON b.id=l.book_id WHERE l.returned IS NULL AND l.due<'2026-12-07';
-- Extension: add borrower pseudonyms, indexes, and query plan analysis.
