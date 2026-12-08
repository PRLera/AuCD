# Построить матрицу, где reach[i][j] = 1, если из вершины i можно
# добраться до вершины j, через любое количество рёбер

import sys

def solve():
    data = sys.stdin.read().split()
    idx = 0

    # количecтвo вершин
    n = int(data[idx])
    idx += 1

    # Читаем матрицу смежности
    reach = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(int(data[idx]))
            idx += 1
        reach.append(row)

    # Алгоритм Флойда-Уоршелла
    for k in range(n):
        for i in range(n):
            for j in range(n):
                # Если есть путь i-k и k-j, то есть путь i-j
                if reach[i][k] == 1 and reach[k][j] == 1:
                    reach[i][j] = 1

    # Выводим матрицу
    for i in range(n):
        print(' '.join(map(str, reach[i])))


solve()