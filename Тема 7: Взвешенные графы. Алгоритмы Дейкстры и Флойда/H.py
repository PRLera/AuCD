import sys


def solve():
    # Читаем весь ввод сразу
    data = sys.stdin.read().split()
    idx = 0

    # Читаем N
    n = int(data[idx]);
    idx += 1

    # Читаем матрицу смежности
    reach = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(int(data[idx]));
            idx += 1
        reach.append(row)

    # Алгоритм Флойда-Уоршелла (булевая версия)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                # Если есть путь i→k и k→j, то есть путь i→j
                if reach[i][k] == 1 and reach[k][j] == 1:
                    reach[i][j] = 1

    # Выводим матрицу транзитивного замыкания
    for i in range(n):
        print(' '.join(map(str, reach[i])))


solve()