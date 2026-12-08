# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeInBetween(self, list1: ListNode, a: int, b: int, list2: ListNode) -> ListNode:
        curra = list1
        for i in range(a - 1):
            curra = curra.next

        currb = list1
        for i in range(b):
            currb = currb.next

        dummy = list2
        while dummy is not None and dummy.next is not None:
            dummy = dummy.next

        nodeafterb = currb.next

        curra.next = list2
        dummy.next = nodeafterb

        return list1

