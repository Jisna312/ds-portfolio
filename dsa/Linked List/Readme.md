# 🔗 Linked List Key Patterns (DSA Notes)



---

#  1. Finding Middle of a Linked List

##  Idea
Use **slow and fast pointers**:
- Slow moves 1 step
- Fast moves 2 steps  
- When fast reaches end, slow is at middle


---
## 🧾 Code

```python
slow = head
fast = head

while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
