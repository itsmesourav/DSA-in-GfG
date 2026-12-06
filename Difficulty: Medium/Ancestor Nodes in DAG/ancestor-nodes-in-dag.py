class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        V = len(adj)
        ans = [[] for _ in range(V)]

        for u in range(V):
            visited = set()
            stack = [u]

            while stack:
                node = stack.pop()

                for neighbor in adj[node]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        ans[neighbor].append(u)
                        stack.append(neighbor)

        return ans