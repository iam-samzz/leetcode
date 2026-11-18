''' Structure of Linked List Node
class Node:
    def __init__(self, data): 
        self.data = data
        self.next = None
'''
class Solution:
    def lengthOfLoop(self, head):
        #code here
        
        slow = head
        fast = head
        
        while fast != None and fast.next != None:
            
            slow = slow.next
            fast = fast.next.next
            
            if fast == slow:
                slow = head
                while fast != slow:
                    fast = fast.next
                    slow = slow.next
                    
                fast = fast.next
                l = 1
                while fast != slow:
                    fast = fast.next
                    l += 1
                return l
        return 0
                    
                    
                