# 🔍 Search Range (First & Last Position)

## 📌 Problem

Given a **sorted array**, return the first and last index of a target.
If not found → `[-1, -1]`.

---

## 💡 Approach

Use **binary search twice**:

* **First occurrence** → when found, move left
* **Last occurrence** → when found, move right

---

## ⏱ Complexity

* Time: **O(log n)**
* Space: **O(1)**

---

## 🧠 Key Idea

> Don’t stop at match — continue binary search to find boundaries
