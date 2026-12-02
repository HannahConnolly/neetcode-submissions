# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        curr = head
        prev = None
        
        # prev curr next

        # Save temp var for 'next'
        # curr.next -> next
        # temp = curr.next

        # Reverse dir
        # curr.next -> prev
        # prev = curr

        # 

        while curr:

            # Save temp var for next
            temp = curr.next
            
            # Reverse dir
            curr.next = prev
            print(curr.val, curr.next)

            # Set curr as prev
            prev = curr

            # Iterate to next
            curr = temp

        return prev

