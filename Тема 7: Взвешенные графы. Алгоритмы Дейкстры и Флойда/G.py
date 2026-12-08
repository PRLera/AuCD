# Найти минимум длин всех возможных путей между всеми парами различных вершин.
# Если есть отрицательный цикл — вывести -1

# вершины
n = int(input())

INF = 10 ** 9
dist = []
for i in range(n):
    row = list(map(int, input().split()))
    dist.append(row)

# Алгоритм Флойда-Уоршелла
for k in range(n):
    for i in range(n):
        for j in range(n):
            # если оба пути существуют - перезаписываем
            if dist[i][k] < INF and dist[k][j] < INF:
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

# Если dist[i][i] < 0 для i есть отрицательный цикл
# мин не существует, если в графе есть путь отрицательной длины = бесконечно
has_negative_cycle = False
for i in range(n):
    if dist[i][i] < 0:
        has_negative_cycle = True
        break

if has_negative_cycle:
    print(-1)
else:
    # Находим минимум по всем парам (i != j)
    min_dist = INF
    for i in range(n):
        for j in range(n):
            if i != j and dist[i][j] < min_dist:
                min_dist = dist[i][j]

    if min_dist >= INF:
        print(-1)
    else:
        print(min_dist)