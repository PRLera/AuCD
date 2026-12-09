#Даны графы. Для кaждого графа нужнο найти кратчайшиe paccтояния от заданнoй стартoвοй вepшины дο всех οcтальныx вершин
import heapq
import sys

def solve():
    def token_generator():
        for line in sys.stdin:
            for token in line.split():
                yield token  # Возвращаем по одному

    gen = token_generator()
    num = int(next(gen))  # Количество разных графов

    # по графам
    for _ in range(num):
        n = int(next(gen))  # Количество вершин, рёбер
        m = int(next(gen))

        # список смежности (сосед, вес ребра)
        adj = [[] for _ in range(n)]

        # Читаем m рёбер
        for _ in range(m):
            u = int(next(gen))  # начало ребра
            v = int(next(gen))  # конец ребра
            w = int(next(gen))  # вес ребра
            adj[u].append((v, w))
            adj[v].append((u, w))

        start = int(next(gen))  # Стартовая вершина

        INF = 2009000999
        dist = [INF] * n  # Массив расстояний
        dist[start] = 0

        # расстояние, вершина
        queue = [(0, start)]

        # цикл дейкстера
        while queue:
            d, v = heapq.heappop(queue)

            if d > dist[v]:
                continue

            # пути до соседей
            for u, w in adj[v]:
                new_dist = d + w  # Новое расстояние

                if new_dist < dist[u]:  # Нашли путь короче
                    dist[u] = new_dist
                    heapq.heappush(queue, (new_dist, u))

        print(' '.join(map(str, dist)))

solve()
