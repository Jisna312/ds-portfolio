### Key learnings

## Finding middle of linked list 
** use a slow and fast pointers**
```python
  slow = head
  fast = head
 # Middle of linked list
  while fast and fast.next:
      slow = slow.next
      fast= fast.next.next
