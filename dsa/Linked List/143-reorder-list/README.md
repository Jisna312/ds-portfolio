# 🔗 Reorder List (LeetCode 143)

## 📌 Problem Statement

Given the head of a singly linked list, reorder it in-place:
	<li>The number of nodes in the list is in the range <code>[1, 5 * 10<sup>4</sup>]</code>.</li>
	<li><code>1 &lt;= Node.val &lt;= 1000</code></li>
</ul>
L0 → L1 → L2 → ... → Ln
to:
L0 → Ln → L1 → Ln-1 → L2 → Ln-2 → ..

You are not allowed to modify node values — only pointers can be changed.

---

##  Approach



### 1. Find Middle
Use slow and fast pointers to split the linked list into two halves.

### 2. Reverse Second Half
Reverse the second half of the list in-place.

### 3. Merge Alternately
Merge nodes from the first and reversed second half one by one.

---

##  Key Idea

Instead of repeatedly finding the last node (O(n²)), we:
> Reverse the second half once and merge efficiently in O(n).

---

## ⏱ Complexity

- **Time Complexity:** O(n)  
- **Space Complexity:** O(1) (in-place)

---

