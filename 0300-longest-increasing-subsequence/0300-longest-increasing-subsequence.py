# Greedy or binary search

class Solution:

    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        res = []

        for num in nums:
            if not res or num > res[-1]:
                res.append(num)

            else:
                l = 0
                h = len(res) - 1

                while l <= h:
                    mid = (l + h) // 2

                    if res[mid] >= num:
                        h = mid - 1
                    else:
                        l = mid + 1

                res[l] = num

        return len(res)

        