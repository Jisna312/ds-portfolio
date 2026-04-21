### Managers with At Least 5 Direct Reports

**Problem**
Find managers who have **at least 5 employees** reporting directly to them.

---

### Approach

**SQL**

* Self join `Employee` table (employee ↔ manager)
* Group by `managerId` and manager name
* Count number of direct reports
* Filter where count ≥ 5

**Pandas**

* Merge DataFrame on `managerId = id`
* Group by `managerId` and manager name
* Count employees per manager
* Filter where count ≥ 5
* Select manager names

---


### Complexity

* **Time:** O(n)
* **Space:** O(n)

---

### Key Idea

Use a **self join / merge** and **group counting** to identify managers with many direct reports.
