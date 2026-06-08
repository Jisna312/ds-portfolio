# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        head = None
        current = None
        head1 = l1
        head2=l2
        value = 0
        while head1 or head2:
            val1 = head1.val if head1 else 0
            val2 = head2.val if head2 else 0
            value += val1 + val2
            if head1:
                head1 = head1.next
            if head2: 
                head2 = head2.next
        
            
                
            if value>9:
                value=value-10
                if head is None:
                    head = ListNode(value)   # first node
                    current = head
                else:
                    current.next = ListNode(value)
                    current = current.next
                value=1
            
                
            else:
                if head is None:
                    head = ListNode(value)   # first node
                    current = head
                else:
                    current.next = ListNode(value)
                    current = current.next
                value=0
            if not head1 and not head2 and value==1:
                current.next =ListNode(1)
                current = current.next
                
        return head