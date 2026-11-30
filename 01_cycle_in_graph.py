def dfs(graph, vertex, parent, visited):
    visited.add(vertex)
    for neighbour in graph[vertex]:
        if neighbour != parent:
            if neighbour in visited or dfs(graph, neighbour, vertex, visited):
                return True
    return False

def cycle(graph):
    visited = set()
    for p in graph:
        if len(graph[p]) != len(set(graph[p])):
            return True
        if p not in visited:
            if dfs(graph, p, None, visited):
                return True
    return False


# Для каждой вершины графа запускаем смотрим, есть ли кратные ребра и запускаем обход в глубину
# Если в процессе обхода мы пришли в вершину(игнорируя ту, из которой мы пришли), которую раньше посещали => есть цикл
