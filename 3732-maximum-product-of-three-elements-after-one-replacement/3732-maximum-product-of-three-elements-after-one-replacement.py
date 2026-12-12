class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key=abs)
        n = len(nums)

        return abs(nums[n - 1]) * abs(nums[n - 2]) * 100000