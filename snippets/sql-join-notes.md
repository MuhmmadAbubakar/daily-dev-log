# SQL joins in plain words

- INNER JOIN keeps only rows that match on both sides.
- LEFT JOIN keeps every left row, with NULLs where the right side has no match.
- A join can duplicate rows when the right side has several matches, so check counts before and after.

When a report total looks too high, a multiplying join is the first thing to check.
