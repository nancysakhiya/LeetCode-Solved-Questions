class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        n = len(nums)
        m = len(operations)

        # we store every element of nums in hashmap with its index
        mpp = {}
        for i in range(n):
            mpp[nums[i]] = i

        for op in operations:
            old = op[0]
            new = op[1]

            idx = mpp[old]

            nums[idx] = new

            mpp[new] = idx
            del mpp[old]

        return nums