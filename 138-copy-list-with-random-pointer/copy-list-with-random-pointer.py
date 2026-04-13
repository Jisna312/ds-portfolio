"""
# Definition for a Node.
class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution(object):
    def copyRandomList(self, head):
        if not head:
            return None
        new ={}
        curr = head
        while curr:
            new[curr] = Node(curr.val)
            curr = curr.next
        curr = head
        while curr:
            new[curr].next = new.get(curr.next)
            new[curr].random = new.get(curr.random)
            curr = curr.next
        return new[head]
        