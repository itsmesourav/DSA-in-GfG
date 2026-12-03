
class Solution:
    def isCyclic(self, adj):

        V = len(adj)
        visited = [False] * V
        path = [False] * V

        def dfs(node):
            visited[node] = True
            path[node] = True

            for neighbour in adj[node]:

                if not visited[neighbour]:
                    if dfs(neighbour):
                        return True

                elif path[neighbour]:
                    return True

            path[node] = False
            return False

        for i in range(V):
            if not visited[i]:
                if dfs(i):
                    return True

        return False
