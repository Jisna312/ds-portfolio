### Find Customers Without Referee 2

**Problem**
Find customers whose `referee_id` is **not equal to 2** or is **NULL**.

---

### Approach

**SQL**

* Filter rows from `Customer`
* Keep records where `referee_id != 2`
* Include rows where `referee_id IS NULL`

**Pandas**

* Apply boolean filtering on `referee_id`
* Use `!= 2` for comparison
* Use `.isna()` to include missing values
* Select `name` column

---


### Key Idea

Use **conditional filtering** and handle **NULL values properly** (`IS NULL` in SQL, `.isna()` in pandas).
