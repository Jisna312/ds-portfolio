# Combine Two Tables

## Problem
Retrieve each person's first name, last name, city, and state (if available).

---

## Approach

### SQL
- Left join Person with Address on `personId`
- Select required columns

### Pandas
- Left merge on `personId`
- Select relevant columns

---

## Complexity
- Time: O(n)
- Space: O(n)

---

## Key Idea
Use left join to include all records from one table and match available data from another.
