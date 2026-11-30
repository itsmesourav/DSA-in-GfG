from collections import deque

class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:

        MOD = 10**9 + 7
        n = len(adj)

        indegree = [0] * n

        # Calculate indegree of every vertex
        for i in range(n):
            for neighbor in adj[i]:
                indegree[neighbor] += 1

        # Topological sorting using BFS
        q = deque()

        for i in range(n):
            if indegree[i] == 0:
                q.append(i)

        dp = [0] * n
        dp[u] = 1

        while q:
            node = q.popleft()

            for neighbor in adj[node]:

                dp[neighbor] = (dp[neighbor] + dp[node]) % MOD

                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    q.append(neighbor)

        return dp[v]