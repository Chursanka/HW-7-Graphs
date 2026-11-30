def is_two_parts(graph):
    colors = {}
    for vertex in graph:
        colors[vertex] = 0
    
    def dfs(node, c):
        colors[node] = c
        for neighbour in graph[node]:
            if colors[neighbour] == 0:
                if not dfs(neighbour, -c):
                    return False
            elif colors[neighbour] == colors[node]:
                return False
        return True
    
    for vertex in graph:
        if colors[vertex] == 0:
            if not dfs(vertex, 1):
                return False
    return True
# Красим все вершины в два цвета, если две соседние вершины одного цвета - граф не двудольный
# Перебираем все вершины; (если вершина не покрашена - красим) И смотрим на ее соседей, если цвета совпадают - False
# Если мы перебрали все вершины и "конфликта цветов" не произошло - граф двудольный
