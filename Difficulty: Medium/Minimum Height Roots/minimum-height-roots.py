
from collections import deque

class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:

        n = len(adj)

        # If only one node exists
        if n == 1:
            return [0]

        # Calculate degree of each node
        degree = [len(adj[i]) for i in range(n)]

        # Store all leaf nodes
        q = deque()

        for i in range(n):
            if degree[i] == 1:
                q.append(i)

        remaining = n

        # Remove leaves level by level
        while remaining > 2:

            size = len(q)
            remaining -= size

            for _ in range(size):
                node = q.popleft()

                for neighbor in adj[node]:
                    degree[neighbor] -= 1

                    if degree[neighbor] == 1:
                        q.append(neighbor)

        return list(q)
