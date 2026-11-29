from collections import deque

class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        n = len(adj)

        visited = [False] * n
        queue = deque([(u, 0)])

        visited[u] = True

        while queue:
            node, dist = queue.popleft()

            if node == v:
                return dist

            for neighbor in adj[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append((neighbor, dist + 1))

        return -1