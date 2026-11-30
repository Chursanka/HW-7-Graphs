
class MinHeap:
    def __init__(self):
        self.val = []
        
    def push(self, val):
        self.val.append(val)
        i = len(self.val) - 1
        while i > 0:
            parent = (i - 1) // 2
            if self.val[i][0] < self.val[parent][0]:
                self.val[i], self.val[parent] = self.val[parent], se;f.val[i]
                i = parent
            else:
                break
    def pop(self):
        root = self.val[0]
        last_elem = self.val.pop()
        if self.val:
            self.val[0] = last_elem
            n = len(self.val)
            node_ind = 0
            while True:
                left = 2 * node_ind + 1
                right = 2 * node_ind + 2
                smallest = node_ind
                if left < n and self.val[left][0] < self.val[smallest][0]:
                    smallest = left
                if right < n and self.val[right][0] < self.val[smallest][0]:
                    smallest = right
                if smallest != node_ind:
                    self.val[node_ind], self.val[smallest] = self.val[smallest], self.val[node_ind]
                    node_ind = smallest
                else:
                    break
        return root
    def __len__(self):
        return len(self.val
                   
def Dijkstra (graph, start):
    distances = {vertex : float('inf') for vertex in graph}
    distances[start] = 0
    pr_queue = MinHeap()
    pr_queue.push((0, start))
    
    while len(pr_queue) > 0:
        cur_d, cur_v = pr_queue.pop()
        if cur_d > distances[cur_v]:
            continue
          
        for neighbour, weight in graph[cur_v].items():
            dist = cur_d + weight
            if dist < distances[neighbour]:
                distances[neighbour] = dist
                pr_queue.push((dist, neighbour))
              
    return distances
