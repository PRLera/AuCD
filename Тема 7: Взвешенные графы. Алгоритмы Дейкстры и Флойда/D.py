import heapq

# Читаем N
n = int(input())

# Читаем цены бензина
prices = list(map(int, input().split()))

# Читаем M
m = int(input())

# Список смежности
adj = [[] for _ in range(n)]

# Читаем дороги
for _ in range(m):
    u, v = map(int, input().split())
    u -= 1  # переводим в 0-индексацию
    v -= 1
    adj[u].append(v)
    adj[v].append(u)  # двусторонние дороги

# Массив минимальной стоимости
INF = float('inf')
cost = [INF] * n
cost[0] = 0  # начинаем из города 1 (индекс 0)

# Очередь с приоритетом: (стоимость, город)
queue = [(0, 0)]

# Алгоритм Дейкстры
while queue:
    c, v = heapq.heappop(queue)

    if c > cost[v]:
        continue

    # Если достигли города N — выходим
    if v == n - 1:
        break

    for u in adj[v]:
        # Стоимость перехода в город u = цена бензина в городе v
        new_cost = c + prices[v]
        if new_cost < cost[u]:
            cost[u] = new_cost
            heapq.heappush(queue, (new_cost, u))

# Выводим результат
if cost[n - 1] == INF:
    print(-1)
else:
    print(cost[n - 1])