def graph_is_tree(graph, start):
    visited = []
    queue = [start]
    parent = {start : None}
    
    while len(queue) > 0:
        vertex = queue.pop()
        visited.append(vertex)
        for neighbour in graph[vertex]:
            if neighbour not in visited:
                queue.append(neighbor)
                parent[neighbor] = vertex
            else:
                if parent[vertex] != neighbor:
                    return False
    return len(visited) == len(graph)
