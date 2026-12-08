# Читаем N и M
n, m = map(int, input().split())

# Инициализируем матрицу расстояний
INF = 10 ** 9
dist = [[INF] * n for _ in range(n)]

# Расстояние от вершины до самой себя = 0
for i in range(n):
    dist[i][i] = 0

# Читаем дороги
for _ in range(m):
    s, e, l = map(int, input().split())
    s -= 1  # переводим в 0-индексацию
    e -= 1
    # Дорога двусторонняя
    if l < dist[s][e]:  # если несколько дорог — берём минимальную
        dist[s][e] = l
        dist[e][s] = l

# Алгоритм Флойда-Уоршелла
for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

# Для каждой вершины находим максимальное расстояние до остальных
best_building = 1  # по умолчанию — первое здание
best_max_dist = INF

for i in range(n):
    max_dist = 0
    for j in range(n):
        if dist[i][j] > max_dist:
            max_dist = dist[i][j]

    # Выбираем здание с минимальным максимальным расстоянием
    # Если одинаковые — берём с наименьшим номером (строго <)
    if max_dist < best_max_dist:
        best_max_dist = max_dist
        best_building = i + 1  # переводим в 1-индексацию

print(best_building)