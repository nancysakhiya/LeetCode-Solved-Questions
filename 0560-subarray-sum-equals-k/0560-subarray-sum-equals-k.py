class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # if the array has only positive and zero
        # sliding window type
        n = len(nums)

        prefix_sum = 0
        cnt = 0
        mpp = {0: 1}

        for num in nums:
            prefix_sum += num

            needed = prefix_sum - k

            if needed in mpp:
                cnt += mpp[needed]

            mpp[prefix_sum] = mpp.get(prefix_sum, 0) + 1

        return cnt
