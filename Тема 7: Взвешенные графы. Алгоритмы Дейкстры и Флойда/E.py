import heapq
import sys


def solve():
    # Читаем весь ввод
    input_data = sys.stdin.buffer.read().decode()
    tokens = input_data.split()

    if not tokens:
        print(-1)
        return

    idx = 0

    # Читаем N (количество деревень)
    n = int(tokens[idx]);
    idx += 1

    # Проверяем, что есть ещё данные
    if idx >= len(tokens):
        print(-1)
        return

    # Читаем d и v (начало и конец)
    d = int(tokens[idx]);
    idx += 1
    v = int(tokens[idx]);
    idx += 1

    # Проверяем валидность
    if d < 1 or d > n or v < 1 or v > n:
        print(-1)
        return

    # Проверяем, что есть ещё данные
    if idx >= len(tokens):
        print(-1)
        return

    # Читаем R (количество рейсов)
    r = int(tokens[idx]);
    idx += 1

    # Список рейсов для каждой деревни
    buses = [[] for _ in range(n + 1)]

    # Читаем рейсы
    for _ in range(r):
        if idx + 3 >= len(tokens):
            break

        dep_village = int(tokens[idx]);
        idx += 1
        dep_time = int(tokens[idx]);
        idx += 1
        arr_village = int(tokens[idx]);
        idx += 1
        arr_time = int(tokens[idx]);
        idx += 1

        # Проверяем валидность
        if 1 <= dep_village <= n and 1 <= arr_village <= n:
            buses[dep_village].append((dep_time, arr_village, arr_time))

    # Сортируем рейсы по времени отправления
    for i in range(1, n + 1):
        buses[i].sort()

    # Массив минимального времени прибытия
    INF = float('inf')
    arrival = [INF] * (n + 1)
    arrival[d] = 0  # в момент 0 мы в деревне d

    # Очередь с приоритетом: (время, деревня)
    queue = [(0, d)]

    # Алгоритм Дейкстры
    while queue:
        t, village = heapq.heappop(queue)

        # Если уже нашли более раннее время — пропускаем
        if t > arrival[village]:
            continue

        # Если достигли цели — выходим
        if village == v:
            break

        # Проходим по всем рейсам из текущей деревни
        for dep_time, arr_village, arr_time in buses[village]:
            # Если рейс отправляется не раньше, чем мы прибыли
            if dep_time >= t:
                new_time = arr_time
                if new_time < arrival[arr_village]:
                    arrival[arr_village] = new_time
                    heapq.heappush(queue, (new_time, arr_village))

    # Выводим результат
    if arrival[v] == INF:
        print(-1)
    else:
        print(arrival[v])


solve()