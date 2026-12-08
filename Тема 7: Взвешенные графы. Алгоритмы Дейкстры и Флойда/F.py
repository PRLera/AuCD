# Читаем N, s, t
n, s, t = map(int, input().split())

# Читаем матрицу смежности
INF = 10**9  # большое число вместо бесконечности
dist = []
for i in range(n):
    row = list(map(int, input().split()))
    # Заменяем -1 (нет ребра) на INF
    for j in range(n):
        if row[j] == -1:
            row[j] = INF
    dist.append(row)

# Алгоритм Флойда-Уоршелла
# Перебираем все промежуточные вершины k
for k in range(n):
    for i in range(n):
        for j in range(n):
            # Если путь через k короче — обновляем
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

# Выводим результат
# Вершины в задаче нумеруются с 1, поэтому s-1 и t-1
if dist[s - 1][t - 1] >= INF:
    print(-1)  # пути нет
else:
    print(dist[s - 1][t - 1])