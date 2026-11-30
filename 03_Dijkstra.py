# Структура данных MinHeap взята из ДЗ №5 02_join_sort_array.py
class MinHeap():
    def __init__(self):
        self.val = []
        
    def push(self, val):
        self.val.append(val)
        # Просеивание вверх
        i = len(self.val) - 1
        while i > 0:
            j = (i - 1) // 2
            if self.val[i][0] < self.val[j][0]:
                t = self.val[j]
                self.val[j] = self.val[i]
                self.val[i] = t
                i = j
            else:
                break
        return None
        
    def pop(self):
        root = self.val[0]
        self.val[0] = self.val[-1]
        self.val.pop(-1)
        # Просеивание вниз
        n = len(self.val)
        node_ind = 0
        ind_swap = 0
        flag = 0   # Нужно ли менять узлы 
        while 1:
            left = 2 * node_ind + 1
            right = 2 * node_ind + 2
            if (left < n) and (self.val[left][0] < self.val[ind_swap][0]):
                ind_swap = left
                flag = 1
            if (right < n) and (self.val[right][0] < self.val[ind_swap][0]):
                ind_swap = right
                flag = 1
            if flag:
                t = self.val[ind_swap]
                self.val[ind_swap] = self.val[node_ind]
                self.val[node_ind] = t
                node_ind = ind_swap
                flag = 0
            else:
                break
        return root

        
def Dijkstra (graph, start):
    distances = {vertex : float('inf') for vertex in graph}
    distances[start] = 0
    pr_queue = MinHeap()
    pr_queue.push((0, start))
    
    while len(pr_queue.val) > 0:
        cur_d, cur_v = pr_queue.pop()
        if cur_d > distances[cur_v]:
            continue
          
        for neighbour, weight in graph[cur_v].items():
            dist = cur_d + weight
            if dist < distances[neighbour]:
                distances[neighbour] = dist
                pr_queue.push((dist, neighbour))
              
    return distances

# Чтобы обходить вершины с минимальным расстоянием, используем мин-кучу, где минимальный элемент в начале массива
# Сложность: создание словаря - O(V), добавляем/убираем вершины в кучу/из кучи - O(V*logV), при обновлении расстояния мы перебираем рёбра - O(E*logV)
# Если в графе рёбер больше, чем вершин, то сложность  O(logV*(V+E))
