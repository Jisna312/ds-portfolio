### Sales Analysis — First Year per Product

####  Problem

Given a `Sales` table, find all sales that occurred in the **first year each product was sold**.

* For each `product_id`, identify the **earliest year**
* Return **all rows** for that product in that year

---



### Key Idea

* Compute the **minimum year per product**
* Filter rows where `year == first_year`
* Keep **all matching rows**, not just one

---

###  Important Note

Using `ROW_NUMBER()` would return only **one row per product**,
but the problem requires **all sales in the first year**, so aggregation is the correct approach.

---
