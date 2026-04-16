# Second Highest Salary

## Problem
Find the second highest **distinct** salary. Return null if it doesn’t exist.

---

## Approach

### SQL
- Find max salary less than overall max
- Use nested query to get second highest

### Pandas
- Filter salaries less than max
- Take max of remaining values

---

## Complexity
- Time: O(n)
- Space: O(n)

---

## Key Idea
Exclude the highest value, then find the maximum of the remaining salaries.
