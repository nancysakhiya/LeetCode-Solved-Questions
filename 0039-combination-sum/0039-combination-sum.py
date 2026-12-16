class Solution:
    def backtrack(self, i, comb, arr, target, ans):
        n = len(arr)
        if i == n or target < 0:
            return
        if target == 0:
            ans.append(comb.copy())
            return

        comb.append(arr[i])
        #single take
        self.backtrack(i, comb, arr, target - arr[i], ans) # multiple take
        comb.pop() # backtracking
        self.backtrack(i + 1, comb, arr, target, ans)

    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        n = len(candidates)
        ans = []

        self.backtrack(0, [], candidates, target, ans)

        return ans