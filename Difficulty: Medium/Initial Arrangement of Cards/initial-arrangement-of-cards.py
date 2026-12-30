
from collections import deque

class Solution:
    def rotation(self, n: int) -> list[int]:
        q = deque(range(n))
        ans = [0] * n

        for i in range(1, n + 1):
            q.rotate(-i)
            pos = q.popleft()
            ans[pos] = i

        return ans
