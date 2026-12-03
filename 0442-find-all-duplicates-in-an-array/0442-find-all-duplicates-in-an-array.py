class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = []
        
        for i in range(n):
            nextidx = abs(nums[i]) - 1

            if nums[nextidx] > 0:
                nums[nextidx] = -nums[nextidx]
            else:
                res.append(abs(nums[i]))

        return res

