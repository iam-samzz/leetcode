# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        def reverse(head ):
            current = head
            prev = None

            tail = head

            while current != None:
                temp = current.next
                
                current.next = prev

                prev = current

                current = temp
            # new head = prev
            # tail = old head
        
        def length(head):
            current = head
            n = 0
            while current!= None:
                n += 1
                current = current.next
            return n
        
        n = length(head)
        q = n // k
        x = head
        y = head
        p = None
        z = None
        while q != 0:
            #setting y
            count = 0
            while count != k-1:
                y = y.next
                count += 1
            #setting z
            z = y.next

            # now break y's bond
            y.next = None

            #reverse x-y
            reverse(x)

            #now y is new head, x is new tail

            #now lets connect p to y
            if p:
                p.next = y
            else:
                # means no prev
                # so no need to connect
                #so this y is the head of the LinkedList
                head = y
            
            # now lets connect the tail to z
            #tail is x
            x.next = z

            # now lets set things for next iteration
            p =x
            x = z
            y = z

            q -= 1
        return head










        