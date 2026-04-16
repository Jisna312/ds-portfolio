# Consecutive Numbers

## Problem
Find numbers that appear at least three times consecutively.

---

## Approach

### SQL
- Self join Logs table 3 times (consecutive ids)
- Check if all three values are equal

### Pandas
- Use `shift()` to compare current value with previous two
- Filter rows where all three match
- Remove duplicates

---

## Complexity
- Time: O(n)
- Space: O(n)

---

## Key Idea
Compare consecutive rows using self join or shift to detect repeating patterns.
