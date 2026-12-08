import heapq
import sys


def solve():
    # Читаем весь ввод сразу
    data = sys.stdin.read().split()
    idx = 0

    n = int(data[idx]);
    idx += 1  # количество станций
    e = int(data[idx]);
    idx += 1  # станция назначения (дом)
    m = int(data[idx]);
    idx += 1  # количество рейсов

    # trains[r] = список остановок рейса r: [(станция, время), ...]
    trains = []
    # station_trains[v] = список (индекс_рейса, индекс_остановки) для станции v
    station_trains = [[] for _ in range(n + 1)]

    for r in range(m):
        k = int(data[idx]);
        idx += 1  # количество остановок рейса
        stops = []
        for i in range(k):
            s = int(data[idx]);
            idx += 1  # станция
            t = int(data[idx]);
            idx += 1  # время остановки
            stops.append((s, t))
            station_trains[s].append((r, len(stops) - 1))
        trains.append(stops)

    # Дейкстра по времени
    INF = float('inf')
    dist = [INF] * (n + 1)
    dist[1] = 0  # в момент 0 мы на станции 1

    queue = [(0, 1)]  # (время, станция)

    while queue:
        d, v = heapq.heappop(queue)

        # Если уже нашли более раннее время — пропускаем
        if d > dist[v]:
            continue

        # Если достигли цели — выходим
        if v == e:
            break

        # Пробуем все рейсы, останавливающиеся в станции v
        for r, i in station_trains[v]:
            # Время остановки этого рейса в станции v
            train_time_at_v = trains[r][i][1]

            # Если электричка уже уехала — пропускаем
            if train_time_at_v < d:
                continue

            # Едем на все последующие остановки этого рейса
            for j in range(i + 1, len(trains[r])):
                ns, nt = trains[r][j]
                if nt < dist[ns]:
                    dist[ns] = nt
                    heapq.heappush(queue, (nt, ns))

    # Выводим результат
    if dist[e] == INF:
        print(-1)
    else:
        print(dist[e])


solve()