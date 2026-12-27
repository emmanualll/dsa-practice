class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        color = [-1] * len(graph)

        for start in range(len(graph)):
            if color[start] != -1:
                continue
            
            color[start] = 0
            q = deque()
            q.append(start)

            while q:
                node = q.popleft()
                for nei in graph[node]:
                    if color[nei] == -1:
                        color[nei] = 1 - color[node]
                        q.append(nei)
                    elif color[nei] == color[node]:
                        return False
            
        return True
