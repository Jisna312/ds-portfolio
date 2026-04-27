### Employee Bonus Filtering — Pandas & SQL

#### 🧩 Problem

Given two tables:

* `Employee(empId, name, ...)`
* `Bonus(empId, bonus)`

Return the names and bonuses of employees who:

* Have a bonus **less than 1000**, OR
* **Do not have a bonus record**

---


#### 🧠 Key Concepts

* **Left Join**

  * Keeps all employees
  * Missing matches in `Bonus` become `NULL` (SQL) / `NaN` (Pandas)

* **Filtering Logic**

  * `bonus < 1000` → low bonus
  * `bonus IS NULL` / `.isna()` → no bonus record

* **Operator Mapping**

  * SQL `OR` ↔ Pandas `|`
  * SQL `NULL` ↔ Pandas `NaN`

---


