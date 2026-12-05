# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverse(self, head):
        if head is None or head.next is None:
            return head

        newhead = self.reverse(head.next)

        front = head.next
        front.next = head
        head.next = None

        return newhead

    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head

        n = 0
        curr = head
        while curr is not None:
            n += 1
            curr = curr.next

        k = k % n
        if k == 0:
            return head

        # first reverse entire list
        head = self.reverse(head)

        # first k node
        firsttail = head
        for i in range(k - 1):
            firsttail = firsttail.next

        # second head
        secondhead = firsttail.next
        firsttail.next = None

        # traverse both parts
        firsthead = self.reverse(head)
        secondhead = self.reverse(secondhead)

        # combine them
        head.next = secondhead

        return firsthead

        