# Combination Sum

##  Problem
Given an array of distinct integers `candidates` and a target integer `target`, 
return all unique combinations where the chosen numbers sum to `target`.

- You can use the same number **unlimited times**
- Combinations must be **unique**

---

##  Approach: Backtracking

We use **backtracking (DFS)** to explore all possible combinations.

At each step:
- Choose a number
- Add it to current combination (`path`)
- Recurse with updated sum
- Backtrack (remove last element)

---

##  Key Idea

- If `total == target` → store the combination
- If `total > target` → stop exploring that path
- Use `start` index to avoid duplicates
- Reuse same element by calling recursion with same index `i`

---

##  Algorithm

1. Start with empty path and sum = 0
2. Loop through candidates starting from `start`
3. Add candidate to path
4. Recurse with updated total
5. Remove last element (backtrack)
6. Repeat

---

## Complexity
-recursion depth ~ O(T/M), M= smallest number in the list
-Time complexity ~ exponential as we check all combinations, time grows exponentially. N*N*N*N*.. (depth times) depth = T/M
-space ~ recursion depth+ result storage
