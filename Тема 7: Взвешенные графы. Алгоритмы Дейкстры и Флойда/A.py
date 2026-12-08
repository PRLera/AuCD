import heapq

# Читаем N, S, F
n, s, f = map(int, input().split())

# Читаем матрицу смежности
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

# Массив расстояний (изначально бесконечность)
INF = float('inf')
dist = [INF] * n
dist[s - 1] = 0  # расстояние от S до S = 0

# Очередь с приоритетом: (расстояние, вершина)
# Вершины нумеруются с 0, поэтому s-1
queue = [(0, s - 1)]

# Алгоритм Дейкстры
while queue:
    d, v = heapq.heappop(queue)

    # Если уже нашли более короткий путь — пропускаем
    if d > dist[v]:
        continue

    # Проходим по всем соседям вершины v
    for u in range(n):
        # Если есть ребро v→u (matrix[v][u] != -1)
        if matrix[v][u] != -1:
            new_dist = d + matrix[v][u]
            # Если нашли более короткий путь до u
            if new_dist < dist[u]:
                dist[u] = new_dist
                heapq.heappush(queue, (new_dist, u))

# Выводим результат
if dist[f - 1] == INF:
    print(-1)  # пути нет
else:
    print(dist[f - 1])