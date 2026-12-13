class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)

        res = list(s)

        for i in range(1, n, 2):
            ch = s[i - 1]
            num = int(s[i])

            newchar = chr(ord(ch) + num)

            res[i] = newchar

        return ''.join(res)

