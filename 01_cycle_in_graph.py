def dfs(graph, vertex, parent, visited):
    visited.append(vertex)
    for neighbour in graph[vertex]:
        if neighbour != parent:
            if neighbour in visited or dfs(graph, neighbour, vertex, visited):
                return True
    return False

def cycle(graph):
    visited = []
    for p in graph:
        if p not in visited:
            if dfs(graph, p, None, visited):
                return True
    return False

