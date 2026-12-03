class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # tortoise method of cycle detection in linked list
        # here we can assume this array as linkedlist. 

        slow = nums[0]
        fast = nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        slow = nums[0]

        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow
