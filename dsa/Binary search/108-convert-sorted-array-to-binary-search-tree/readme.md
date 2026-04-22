#  Convert Sorted Array to Height-Balanced BST

##  Problem

Given a **sorted (ascending) array**, convert it into a **height-balanced Binary Search Tree (BST)**.

---

##  Approach

Use **divide and conquer**:

* Pick the **middle element** as the root
* Recursively build:

  * Left subtree from left half
  * Right subtree from right half

---

##  Key Idea

> Middle element ensures the tree remains balanced

---

##  Complexity

* Time: **O(n)**
* Space: **O(log n)** (recursion stack)

---

## 🔥 Takeaway

* Sorted array + BST → **choose middle recursively**
* This guarantees **minimum height**
