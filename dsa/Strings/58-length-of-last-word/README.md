# Length of Last Word

##  Problem
Given a string `s` consisting of words and spaces, return the **length of the last word**.

- A word is defined as a sequence of non-space characters
- The string may contain leading/trailing spaces

---

##  Approach: Reverse Traversal

We scan the string **from right to left** to efficiently find the last word.

### Key idea:
- Skip trailing spaces
- Start counting characters when we hit a non-space
- Stop when we encounter a space after counting starts

---

##  Algorithm

1. Initialize `count = 0`
2. Traverse string from end → beginning
3. If character is not a space:
   - Increment `count`
4. If character is a space **and count > 0**:
   - Return `count` (we finished last word)
5. If loop ends, return `count`

---

## Time Complexity
O(n) → single pass through string
## Space Complexity
O(1) → constant extra space
