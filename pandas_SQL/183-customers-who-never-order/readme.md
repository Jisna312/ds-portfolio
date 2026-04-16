# Customers Who Never Order

## Problem
Find customers who have never placed any orders.

---

## Approach

### SQL
- Left join Customers with Orders
- Keep rows where no matching order exists (`NULL`)

### Pandas
- Left merge on `id = customerId`
- Filter rows where `customerId` is null

---

## Complexity
- Time: O(n)
- Space: O(n)

---

## Key Idea
Use left join and filter unmatched rows to find missing relationships.
