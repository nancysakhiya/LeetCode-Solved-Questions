class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        nums.sort()
        n = len(nums)
        res = []
        for i in range(1, n):
            if nums[i] == nums[i - 1]:
                res.append(nums[i])

        return res
