 Valid Palindrome (LeetCode 125)

## 📌 Problem Statement

A phrase is a palindrome if, after:
- Converting all uppercase letters to lowercase
- Removing all non-alphanumeric characters  

it reads the same forward and backward.

👉 Alphanumeric characters include **letters and numbers**.

Given a string `s`, return `true` if it is a palindrome, otherwise return `false`.

---

## 💡 Approach

We use the **Two Pointers technique**:

- `l` starts from the beginning
- `r` starts from the end
- Skip all non-alphanumeric characters
- Compare characters after coverting it to lower case

---

## 🧠 Key Idea


> Directly compare valid characters from both ends

This makes the solution **space-efficient (O(1))**.

---


## ⏱ Complexity

- **Time Complexity:** O(n)  
- **Space Complexity:** O(1) (in-place)
