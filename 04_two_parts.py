def is_two_parts(graph):
    n = len(graph)
    colors = [0] * n

    def dfs(node, c):
        colors[node] = c
        for neighbour in graph[node]
            if colors[neighbour] == 0:
                if !dfs(neighbour, -c):
                    return False
                  
            elif colors[neighbour] == colors[node]:
                return False
        return True
    
    for i in range(n):
        if colors[i] == 0:
            if !dfs(i, 1):
                return False
    return True
