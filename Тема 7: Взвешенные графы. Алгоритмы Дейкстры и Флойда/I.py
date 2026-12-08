# Найти здание, для которого максимальное расстояние до всех остальных зданий минимально
# количество зданий, дорог
n, m = map(int, input().split())

INF = 10 ** 9
dist = [[INF] * n for _ in range(n)] #  матрица расстояний

# Расстояние от вершины до самой себя = 0
for i in range(n):
    dist[i][i] = 0

# Читаем дороги
for _ in range(m):
    # s, e — концы дороги, l — длина
    s, e, l = map(int, input().split())
    s -= 1  # переводим в 0-индексацию
    e -= 1
    if l < dist[s][e]:  # если несколько дорог — берём минимальную
        dist[s][e] = l
        dist[e][s] = l

# Алгоритм Флойда-Уоршелла, находим кратчайшие пути между всеми парами зданий
for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

# Для каждой вершины - макc расстояние до остальных
best_building = 1  # первое здание
best_max_dist = INF

for i in range(n):
    max_dist = 0
    for j in range(n):
        if dist[i][j] > max_dist:
            max_dist = dist[i][j]

    # Выбираем здание с минимальным максимальным расстоянием
    if max_dist < best_max_dist:
        best_max_dist = max_dist
        best_building = i + 1  # переводим в 1-индексацию

print(best_building)