# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        def length(head):
            current = head
            n = 0
            while current != None:
                n += 1
                current = current.next
            
            return n
        
        if not head:
            return
        n = length(head)

        #removing the repated rotations by taking only the reminder.
        if k == n:
            return head
        elif k > n:
            k = k % n
        
        # now we found the original k
        ''' since we want to break the node before the kth node from back, we are taking k + 1, so x will eventually reach that node before kth node from back '''
        k = k + 1

        #now lets set up initial position of x , y
        x = head
        y = head
        count = 0
        while count != k - 1:
            y = y.next
            count += 1
        
        # now x and y are set.
        # now lets move the x and y 
        while y.next != None:
            x = x.next
            y = y.next
        

        # now x and y are in last pos
        # lets connect  to head
        y.next = head
    
        #lets set the new head to new pos
        head = x.next

        # lets break x.next
        x.next =  None

        return head
