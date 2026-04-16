# Duplicate Emails

## Problem
Find all email addresses that appear more than once.

---

## Approach

### SQL
- Group by email
- Filter using `HAVING COUNT > 1`

### Pandas
- Group by email and count occurrences
- Filter where count > 1

---

## Complexity
- Time: O(n)
- Space: O(n)

---

## Key Idea
Use grouping and counting to identify duplicate values.
