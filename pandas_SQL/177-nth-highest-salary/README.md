# Nth Highest Salary

## Problem
Find the nth highest **distinct** salary. Return null if it doesn’t exist.

---

## Approach

### SQL
- Use `DENSE_RANK()` over salaries (descending)
- Select salary where rank = n

### Pandas
- Remove duplicates
- Sort salaries in descending order
- Return the (n-1)th value if it exists

---

## Complexity
- Time: O(n log n)
- Space: O(n)

---

## Key Idea
Rank or sort distinct values and pick the nth element.
