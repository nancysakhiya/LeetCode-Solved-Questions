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

        nodeafterb = currb.next

        lastnodeoflist2 = list2
        while lastnodeoflist2 is not None and lastnodeoflist2.next is not None:
            lastnodeoflist2 = lastnodeoflist2.next

        curra.next = list2
        lastnodeoflist2.next = nodeafterb

        return list1

