class Solution:
    def unionbyrank(self, a, b, par, rank):
        parA = self.find(a, par, rank)
        parB = self.find(b, par, rank)

        if parA == parB:
            return

        if rank[parA] == rank[parB]:
            par[parB] = parA
            rank[parA] += 1

        elif rank[parA] > rank[parB]:
            par[parB] = parA

        else:
            par[parA] = parB


    def find(self, x, par, rank):
        if par[x] == x:
            return x
        par[x] = self.find(par[x], par, rank)
        return par[x]

    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        par = [0] * n
        for i in range(n):
            par[i] = i

        rank = [0] * n

        for a, b in pairs:
            self.unionbyrank(a, b, par, rank)

        group = {}

        for i in range(n):
            root = self.find(i, par, rank)

            if root not in group:
                group[root] = []

            group[root].append(s[i])

        for root in group:
            group[root].sort(reverse=True)

        # construct the smallest string
        res = []
        for i in range(n):
            root = self.find(i, par, rank)
            smallest = group[root].pop()
            res.append(smallest)

        return ''.join(res)

        


        