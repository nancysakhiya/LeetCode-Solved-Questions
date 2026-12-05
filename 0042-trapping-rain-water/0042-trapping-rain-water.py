class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)

        prefixmax = [0] * n
        prefixmax[0] = height[0]
        for i in range(n):
            prefixmax[i] = max(prefixmax[i - 1], height[i])

        sufixmax = [0] * n
        sufixmax[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            sufixmax[i] = max(sufixmax[i + 1], height[i])

        total = 0
        for i in range(n):
            total += min(prefixmax[i], sufixmax[i]) - height[i]

        return total
