class Node:
    def __init__(self):
        self.data = None
        self.next = None

def find_last(head):
    p = head
    while p.next:
        p = p.next

    return p

def partition(head, pivot):
    h = pivot
    prev = None
    current = head

    
    # partition
    while current != pivot:
        if current.data > pivot.data:
            #connect it to pivot end
            if prev:
                prev.next = current.next
                if current == head:
                    head = current.next
                h.next = current
                h = h.next
                h.next = None
                current = prev.next
            else:
                # current is the first element
                h.next = current
                if current == head:
                    head = current.next
                current = current.next
                h = h.next
                h.next = None
        else:
            # just move forward
            prev = current
            current = current.next

    # return new head
    return head

def quicksort(head):
    if head == None:
        return None
    if head.next == None:
        return head
    
    pivot = find_last(head)

    #after partition
    head = partition(head,pivot)

    p = head
    while p and p.next and p.next != pivot:
        p = p.next
    p.next = None
    


    left_head = quicksort(head)
    right_head = quicksort(pivot.next)
    pivot.next = None

    #merge
    if left_head:
        p = find_last(left_head)
        p.next = pivot
    else:
        left_head = pivot

    pivot.next = right_head

    return left_head

if __name__ == "__main__":
    l11 = Node()
    l12 = Node()
    l13 = Node()
    l14 = Node()

    l11.data , l11.next = -99 , l12
    l12.data , l12.next = 1 , l13
    l13.data , l13.next = 54 , l14
    l14.data , l14.next = 23, None

    head = l11

    head = quicksort(head)

    p = head
    while p:
        print(p.data)
        p = p.next
    
    

