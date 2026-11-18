# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# using O(N) time compelxity and O(1) space complexity
#  by reversing the second half of the link list

class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        
        slow = head
        fast = head

        
        while fast != None and fast.next != None:
            slow = slow.next
            fast = fast.next.next


        if fast:
            slow = slow.next

        prev = None
        current = slow
        while current != None:
            temp = current.next

            # remove the current bond
            current.next = prev
            prev = current 
            current = temp

        head2 = prev
        
        temp1 = head
        temp2 = head2

        while temp2 != None:
            if temp2.val == temp1.val:
                temp1 = temp1.next
                temp2 = temp2.next
            else:
                return False
        return True