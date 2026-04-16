# Delete Duplicate Emails

## Problem
Delete duplicate emails, keeping only the row with the smallest id.

---

## Approach

### SQL
- Self join on email
- Delete rows where id is greater

### Pandas
- Sort by id
- Drop duplicates, keep first occurrence

---

## Complexity
- Time: O(n log n)
- Space: O(n)

---

## Key Idea
Keep the smallest id per group and remove the rest.
