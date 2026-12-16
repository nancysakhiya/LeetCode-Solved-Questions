class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows > len(s):
            return s

        n = len(s)
        rows = [[] for _ in range(numRows)]
        currow = 0
        direction = 1

        for ch in s:
            rows[currow].append(ch)
            
            if currow == 0:
                direction = 1
            if currow == numRows - 1:
                direction = -1

            currow += direction

        ans = ""
        for r in rows:
            ans += ''.join(r)

        return ans

            