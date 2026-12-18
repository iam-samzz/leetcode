"""
# Definition for a Node.
class Node:
    def __init__(self, val, prev, next, child):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        def flat_func(p):
            pointer = p
            tail = None
            while pointer != None:
                if pointer.child:
                    # x is current node which have a child
                    x = pointer

                    # y is current node's next
                    y = pointer.next

                    #now the flat func is receiving the head and tail of the flatten child
                    #recusion is happening
                    (h , t) = flat_func(pointer.child) 

                    # lets put this flatten child in between the x and y
                    x.next = h
                    h.prev  = x

                    t.next = y
                    if y:
                        y.prev = t
                    
                    x.child = None

            
                tail = pointer

                pointer = pointer.next
            
            #where p is head of a child,
            return p , tail
        (h , t ) = flat_func(head)
        return h
            


                