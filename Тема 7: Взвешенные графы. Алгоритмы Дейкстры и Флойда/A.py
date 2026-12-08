#Найти кратчайшее расстояние от вершины S до вершины F в ориентированном взвешенном графе

import heapq

n, s, f = map(int, input().split())

matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

# Массив расстояний (изначально бесконечность)
INF = float('inf')
dist = [INF] * n
dist[s - 1] = 0  # расстояние от S до S = 0

# Очередь: (расстояние, вершина)
queue = [(0, s - 1)]

# Алгоритм Дейкстры
while queue:
    d, v = heapq.heappop(queue)

    # Если расстояние больше — пропускаем
    if d > dist[v]:
        continue

    for u in range(n): # Проходим по всем соседям вершины v
        if matrix[v][u] != -1: # есть ребро v-u
            new_dist = d + matrix[v][u]
            if new_dist < dist[u]:
                dist[u] = new_dist
                heapq.heappush(queue, (new_dist, u))

if dist[f - 1] == INF:
    print(-1)  # пути нет
else:
    print(dist[f - 1])