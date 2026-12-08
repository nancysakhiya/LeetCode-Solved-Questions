class Solution:
    def longestContinuousSubstring(self, s: str) -> int:
        n = len(s)
        maxlen = 1
        curlen = 1

        l = 0
        r = 0

        for i in range(1, n):
            if ord(s[i]) == ord(s[i - 1]) + 1:
                curlen += 1
            else:
                curlen = 1

            maxlen = max(maxlen, curlen)

        return maxlen
