# N городов, в каждом цена бензина. 1 бак = 1 дорога. Добраться из города 1 в город N
# с минимальной стоимостью. Покупать впрок нельзя

import heapq
# n-колич городов, m- колич дорог
n = int(input())

# цены бензина
prices = list(map(int, input().split()))

m = int(input())

adj = [[] for _ in range(n)]

for _ in range(m):
    u, v = map(int, input().split())
    u -= 1  #  0-индексация
    v -= 1
    adj[u].append(v)
    adj[v].append(u)  # двусторонние дороги

# Массив минимальной стоимости
INF = float('inf')
cost = [INF] * n
cost[0] = 0  # начинаем из 1 города

# Очередь: (стоимость, город)
queue = [(0, 0)]

# Алгоритм Дейкстры
while queue:
    c, v = heapq.heappop(queue)

    if c > cost[v]:
        continue

    # Если достигли города N
    if v == n - 1:
        break

    for u in adj[v]:
        # Стоимость перехода в город u = цена бензина в городе v
        new_cost = c + prices[v]
        if new_cost < cost[u]:
            cost[u] = new_cost
            heapq.heappush(queue, (new_cost, u))

if cost[n - 1] == INF:
    print(-1)
else:
    print(cost[n - 1])