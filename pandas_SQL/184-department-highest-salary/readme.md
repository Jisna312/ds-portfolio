# Department Highest Salary

## Problem
Find employees with the highest salary in each department.

---

## Approach

### SQL
- Group by department to get max salary
- Match employees with (departmentId, max salary)

### Pandas
- Merge Employee and Department
- Use `groupby + transform(max)`
- Filter rows where salary equals max

---

## Complexity
- Time: O(n)
- Space: O(n)

---

## Key Idea
Use groupby + max to find top salary per group, then filter matching rows.
