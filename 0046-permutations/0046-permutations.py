class Solution:
    def backtrack(self, nums, comb, ans, used):
        if len(comb) == len(nums):
            ans.append(comb.copy())
            return

        for i in range(len(nums)):
            if used[i]:
                continue

            # take
            comb.append(nums[i])
            used[i] = True
            self.backtrack(nums, comb, ans, used)

            # non take and backtrack
            comb.pop()
            used[i] = False

    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans = []
        used = [False] * n

        self.backtrack(nums, [], ans, used)
        return ans
        