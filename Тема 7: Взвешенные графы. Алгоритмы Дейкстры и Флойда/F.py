# Найти кратчайшее расстояние от s до t в ориентированном взвешенном графе
# количество вершин, начальная и конечная вершина
n, s, t = map(int, input().split())

INF = 10**9
dist = []
for i in range(n):
    row = list(map(int, input().split()))
    # -1 (нет ребра) на INF
    for j in range(n):
        if row[j] == -1:
            row[j] = INF
    dist.append(row)

# Перебираем промежуточные вершины - K, i-начальная, j-конечная
for k in range(n):
    for i in range(n):
        for j in range(n):
            # Если путь через k короче — обновляем
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

# Вершины нумеруются с 1, поэтому s-1 и t-1
if dist[s - 1][t - 1] >= INF:
    print(-1)  # пути нет
else:
    print(dist[s - 1][t - 1])