class Solution:
    def graphColoring(self, adj, m):
        V = len(adj)
        colors = [0] * V

        def isSafe(node, color):
            for neighbor in adj[node]:
                if colors[neighbor] == color:
                    return False
            return True

        def solve(node):
            if node == V:
                return True

            for color in range(1, m + 1):
                if isSafe(node, color):
                    colors[node] = color

                    if solve(node + 1):
                        return True

                    colors[node] = 0

            return False

        return solve(0)