class Solution:
    def backtrack(self, s, res, i, dots, curIP):
        if dots == 4 and i == len(s):
            res.append(curIP[:-1])
            return

        if dots > 4:
            return 

        for j in range(i, min(i + 3, len(s))):
            if int(s[i:j + 1]) < 256 and (i == j or s[i] != '0'):
                self.backtrack(s, res, j + 1, dots + 1, curIP + s[i:j + 1] + ".")


    def restoreIpAddresses(self, s: str) -> list[str]:
        n = len(s)

        if n > 12:
            return []

        res = []

        self.backtrack(s, res, 0, 0, "")
        return res

        