import heapq

# Читаем N, S, F
n, s, f = map(int, input().split())

# Читаем матрицу смежности
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

# Массив расстояний
INF = float('inf')
dist = [INF] * n
dist[s - 1] = 0

# Массив предков (для восстановления пути)
parent = [-1] * n

# Очередь с приоритетом
queue = [(0, s - 1)]

# Алгоритм Дейкстры
while queue:
    d, v = heapq.heappop(queue)

    if d > dist[v]:
        continue

    for u in range(n):
        if matrix[v][u] != -1:
            new_dist = d + matrix[v][u]
            if new_dist < dist[u]:
                dist[u] = new_dist
                parent[u] = v  # запоминаем предка
                heapq.heappush(queue, (new_dist, u))

# Восстанавливаем путь
if dist[f - 1] == INF:
    print(-1)
else:
    path = []
    v = f - 1
    while v != -1:
        path.append(v + 1)  # переводим в 1-индексацию
        v = parent[v]
    path.reverse()

    # Выводим путь
    print(' '.join(map(str, path)))