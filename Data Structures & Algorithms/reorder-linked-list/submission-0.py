# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        l1 = []
        node = head

        while node:
            l1.append(node.val)
            node = node.next

        new_l1 = []

        left = 0
        right = len(l1)-1
        while left <= right:
            if left == right:
                new_l1.append(l1[left])
            else:
                new_l1.append(l1[left])
                new_l1.append(l1[right])
            left += 1
            right -= 1
        dummy = ListNode()
        new_node = dummy
        for i in new_l1:
            new_node.next = ListNode(i)
            new_node = new_node.next
        new_head = dummy.next
        head.next = new_head.next
           