class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix = [0] * n
        prefix[0] = nums[0]

        total = sum((nums))

        mindiff = float('inf')

        ans = 0

        for i in range(n):
            prefix[i] = nums[i] + prefix[i - 1]

            leftavg = prefix[i] // (i + 1)

            if i == n - 1:
                rightavg = 0
            else: 
                rightavg = (total - prefix[i]) // (n - i - 1)

            diff = abs(leftavg - rightavg)
            if diff < mindiff:
                mindiff = diff
                ans = i

        return ans



        