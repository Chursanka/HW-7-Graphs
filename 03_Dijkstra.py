def Dijkstra (graph, start, target):
    distances = {vertex : float('inf') for vertex in graph}
    distances[start] = 0
    pr_queue = [(0, start)]
    
    while len(pr_queue) > 0:
        cur_d, cur_v = heappop(pr_queue) ????
        if cur_v == target:
            return cur_d
        if cur_d > distances[cur_v]:
            continue
          
        for neighbour, weight in graph[cur_v].items(): ???
            dist = cur_d + weight
            if dist < distances[neighbour]:
                distances[neighbour] = dist
                heappush(pr_queue, (dist, neighbour))
              
    return distances[target]
