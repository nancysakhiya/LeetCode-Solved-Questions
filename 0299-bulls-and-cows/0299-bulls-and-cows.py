class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        n = len(secret)
        m = len(guess)

        bulls = 0
        cows = 0

        mpp = {} #we count the frequency
        for num in secret:
            mpp[num] = mpp.get(num, 0) + 1

        # we first count the bulls
        for i in range(len(secret)):
            if secret[i] == guess[i]:
                bulls += 1
                mpp[secret[i]] -= 1

        # now we count the cows
        for i in range(m):
            if secret[i] != guess[i]:
                if mpp.get(guess[i], 0) > 0:
                    cows += 1
                    mpp[guess[i]] -= 1

        return str(bulls) + 'A' + str(cows) + 'B'



        