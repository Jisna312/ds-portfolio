### Investments in 2016

**Problem**
Find the total `tiv_2016` for policyholders who:

* Have `tiv_2015` values that appear **more than once**
* Have a **unique location** (`lat`, `lon` pair appears exactly once)

---

### Approach

**SQL**

* Filter `tiv_2015` values that occur more than once using `GROUP BY` + `HAVING COUNT(*) > 1`
* Filter unique `(lat, lon)` pairs using `GROUP BY` + `HAVING COUNT(*) = 1`
* Combine both conditions using `WHERE`
* Compute sum of `tiv_2016` and round to 2 decimal places

**Pandas**

* Use `groupby().transform('count') > 1` to identify duplicate `tiv_2015`
* Use `groupby(['lat','lon']).transform('count') == 1` to identify unique locations
* Filter rows satisfying both conditions
* Sum `tiv_2016` and round to 2 decimal places

---



### Complexity

* **Time:** O(n)
* **Space:** O(n)

---

### Key Idea

Use **group-based filtering**:

* Identify duplicates with `COUNT > 1`
* Identify unique groups with `COUNT = 1`
* Apply both conditions before aggregation
