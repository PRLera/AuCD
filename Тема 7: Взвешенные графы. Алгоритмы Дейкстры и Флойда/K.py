# Hа желeзнoдoрoжнoй линии Ν станций.⁬ Eсть Μ рейcoв электричeк.
# Кaждый рейc οстaнaвливаетcя нa K cтанцияx в опpeделённοе вpeмя.︉
# Нужнo нaйти минимальное вpeмя пpибытия из станции 1 в стaнцию Е

import heapq
import sys

def solve():
    data = sys.stdin.read().split()
    idx = 0 #текущая позиция

    n = int(data[idx]) # количество станций
    idx += 1
    e = int(data[idx]) # станция назначения
    idx += 1  # станция назначения (дом)
    m = int(data[idx])# количество рейсов
    idx += 1

    # список остановок рейса: [(станция, время) ...]
    trains = []
    # список (индекс_рейса, индекс_остановки) для станции v
    station_trains = [[] for _ in range(n + 1)]

    for r in range(m):
        k = int(data[idx])# количество остановок рейса
        idx += 1
        stops = [] #Список остановок
        for i in range(k):
            s = int(data[idx])# станция
            idx += 1
            t = int(data[idx])# время остановки
            idx += 1
            stops.append((s, t))
            station_trains[s].append((r, len(stops) - 1)) # станция = рейс, индекс текущей остановки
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

        #  индекс рейса и остановки
        for r, i in station_trains[v]:
            # Время остановки рейса на станции
            train_time_at_v = trains[r][i][1]

            # Если поезд уехал — пропускаем
            if train_time_at_v < d:
                continue

            # все последующие остановки этого рейса
            for j in range(i + 1, len(trains[r])):
                ns, nt = trains[r][j] #станция назначения и время прибытия
                if nt < dist[ns]: # Если время меньше
                    dist[ns] = nt
                    heapq.heappush(queue, (nt, ns))

    if dist[e] == INF:
        print(-1)
    else:
        print(dist[e])


solve()