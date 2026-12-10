class Solution:
    def findDiagonalOrder(self, mat: List[List[int]]) -> List[int]:
        n = len(mat)
        m = len(mat[0])

        res = {}

        for i in range(n):
            for j in range(m):
                if i + j not in res:
                    res[i + j] = []

                res[i + j].append(mat[i][j])

        ans = []

        for key in sorted(res):
            if key % 2 == 0:
                res[key].reverse()

            for num in res[key]:
                ans.append(num)

        return ans
        