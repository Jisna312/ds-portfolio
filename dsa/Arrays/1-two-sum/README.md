# Two Sum

## Problem
Given an array `nums` and a `target`, return indices of two numbers such that they add up to the target.  
Each input has exactly one solution.

---

## Approach
Use a hash map to store numbers and their indices.

For each number:
- Find `complement = target - num`
- If complement exists → return answer
- Else store current number

---

## Complexity
- Time: O(n)
- Space: O(n)

---

## Key Idea
Use a dictionary for fast lookup instead of checking all pairs.




