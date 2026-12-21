# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        head=ListNode(0)
        current=head
        carry=0

        while l1 is not None or l2 is not None or carry!=0:
            l1_val=l1.val if l1 is not None else 0
            l2_val=l2.val if l2 is not None else 0

            total=l1_val+l2_val+carry #Add up all the values from the nodes + any carry

            carry=total//10 

            current.next = ListNode(total % 10)
            
            # Move the 'current' pointer forward to the newly created node
            current = current.next
            
            # Advance l1 pointer to the next node if it exists
            if l1 is not None:
                l1 = l1.next
                
            # Advance l2 pointer to the next node if it exists
            if l2 is not None:
                l2 = l2.next
                
        # Return the node right after dummy_head, which is the actual start of the sum
        return head.next
        