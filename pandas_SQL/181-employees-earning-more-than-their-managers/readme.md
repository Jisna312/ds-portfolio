# Employees Earning More Than Their Managers

## Problem
Find employees who earn more than their managers.

---

## Approach

### SQL
- Join Employee table (employee ↔ manager)
- Compare salaries
- Filter where employee salary > manager salary

### Pandas
- Merge on `managerId = id`
- Compare `salary_emp > salary_mgr`
- Select employee names

---

## Complexity
- Time: O(n)
- Space: O(n)

---

## Key Idea
Use a self join/merge to compare each employee with their manager.
