# Two Sum

## Problem
Given an array `nums` and a `target`, return indices of two numbers such that they add up to the target.  
Each input has exactly one solution.

---

## Approach
Use a hash map for **O(1) lookup of complements**.

For each number:
- Find `complement = target - num`
- If a complement exists → return answer
- Else store current number

---

## Complexity
- Time: O(n)
- Space: O(n)

---

## Key Idea
Trade space for time using a hash map to reduce brute-force O(n²) to O(n).




