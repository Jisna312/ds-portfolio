# Two Sum

## 🧩 Problem Statement

Given an array of integers `nums` and an integer `target`, return the indices of the two numbers such that they add up to the target.

* Each input has exactly one solution.
* You may not use the same element twice.
* The answer can be returned in any order.

---

## 💡 Approach

We use a **dictionary (`indices`)** to store elements we’ve already seen along with their indices.

### Steps:

1. Iterate through the array.
2. For each element `nums[i]`, compute:

   ```
   complement = target - nums[i]
   ```
3. Check if the complement exists in the dictionary:

   * If yes → return the stored index and current index.
   * If no → store the current element with its index.

---

## ⚡ Complexity Analysis

* **Time Complexity:** O(n)
* **Space Complexity:** O(n)

---

## 🧠 Key Insight

Instead of checking all pairs (O(n²)), we store previously seen values to instantly check if the required complement exists.

---

## 🧪 Example

**Input:**

```
nums = [2, 7, 11, 15]
target = 9
```

**Output:**

```
(0, 1)
```

---

## 🛠️ Code (Python)

```python
class Solution(object):
    def twoSum(self, nums, target):
        indices = {}
        n = len(nums)
        
        for i in range(n):
            complement = target - nums[i]
            
            if complement in indices:
                return (indices[complement], i)
            
            indices[nums[i]] = i
```

---

## 🚀 Tags

* Arrays
* Hash Map
* LeetCode Easy

---
