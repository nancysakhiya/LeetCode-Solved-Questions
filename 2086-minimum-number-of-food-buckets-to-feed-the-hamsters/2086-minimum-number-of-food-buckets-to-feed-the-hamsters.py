class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        arr = list(hamsters)
        cnt = 0
        n = len(arr)

        for i in range(n):
            if arr[i] == 'H':
                # if bucket is already placed at its left
                if i > 0 and arr[i - 1] == 'B':
                    continue

                # we try place it at the right
                elif i < n - 1 and arr[i + 1] == '.':
                    arr[i + 1] = 'B'
                    cnt += 1

                # if no right then place bucket on the left
                elif i > 0 and arr[i - 1] == '.':
                    arr[i - 1] = 'B'
                    cnt += 1

                else:
                    return -1

        return cnt