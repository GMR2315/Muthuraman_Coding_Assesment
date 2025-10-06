from heapq import heappush, heappop

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def merge_sorted_lists(lists):
    if not lists:
        return None

    heap = []

    
    for idx, node in enumerate(lists):
        if node:  
            heappush(heap, (node.val, idx, node))  

    
    dummy = ListNode(0)
    current = dummy

    while heap:
        val, idx, node = heappop(heap)
        current.next = node
        current = current.next
        if node.next:
            heappush(heap, (node.next.val, idx, node.next))

    return dummy.next

def build_linked_list(arr):
    head = ListNode(0)
    curr = head
    for num in arr:
        curr.next = ListNode(num)
        curr = curr.next
    return head.next

def print_linked_list(node):
    result = []
    while node:
        result.append(node.val)
        node = node.next
    print(result)

lists = [
    build_linked_list([1, 4, 5]),
    build_linked_list([1, 3, 4]),
    build_linked_list([2, 6])
]

merged = merge_sorted_lists(lists)
print_linked_list(merged)  
