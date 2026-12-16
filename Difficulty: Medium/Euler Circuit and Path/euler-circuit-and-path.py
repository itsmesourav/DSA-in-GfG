
class Solution:
    def isEulerCircuit(self, adj):
        n = len(adj)

        # Count vertices having odd degree
        odd = 0

        for i in range(n):
            if len(adj[i]) % 2 != 0:
                odd += 1

        # More than 2 odd-degree vertices
        if odd > 2:
            return 0

        # Check connectivity using DFS
        visited = [False] * n

        # Find first vertex having an edge
        start = -1

        for i in range(n):
            if len(adj[i]) > 0:
                start = i
                break

        # Graph has no edges
        if start == -1:
            return 2

        def dfs(node):
            visited[node] = True

            for neighbor in adj[node]:
                if not visited[neighbor]:
                    dfs(neighbor)

        dfs(start)

        # Check whether all non-isolated vertices are connected
        for i in range(n):
            if len(adj[i]) > 0 and not visited[i]:
                return 0

        # Determine Euler circuit or path
        if odd == 0:
            return 2

        if odd == 2:
            return 1

        return 0
