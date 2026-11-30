def graph_is_tree(graph, start):
    visited = set()
    queue = [start]
    parent = {start : None}
    
    while len(queue) > 0:
        vertex = queue.pop(0)
        visited.add(vertex)
        for neighbour in graph[vertex]:
            if neighbour not in visited:
                if neighbour not in queue:
                    queue.append(neighbour)
                    parent[neighbour] = vertex
                else:
                    if parent[vertex] != neighbour:
                        return False
            else:
                if parent[vertex] != neighbour:
                    return False
    return len(visited) == len(graph)
    
# Дерево - связный граф без циклов
# Если в процессе обхода мы встретили вершину, которую встречали ранее и она не родитель текущей вершины => цикл
# связность проверяется тем, что кол-во посещенных вершир должно совпадать с кол-вом вершин в графе.
# Если не совпадает, то значит компонент связности больше одной => граф несвязный => не дерево
