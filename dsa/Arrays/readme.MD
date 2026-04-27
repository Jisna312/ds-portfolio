### Weekly Learnings

* `nums[i:].sort()` does **not** modify the original list.
  It only sorts a temporary slice, leaving `nums` unchanged.

* To update the original list, use:

  ```python
  nums[i:] = sorted(nums[i:])
  ```

* Key idea:

  * Slicing (`nums[i:]`) creates a **new list**
  * `.sort()` works **in-place**, but only on the object it’s called on


