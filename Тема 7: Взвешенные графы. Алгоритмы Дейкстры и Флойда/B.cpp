#include <cstdio>
#include <vector>
#include <queue>
using namespace std;

const int INF = 2009000999;

int main() {
    int num;
    scanf("%d", &num);
    
    while (num--) {
        int n, m;
        scanf("%d %d", &n, &m);
        
        // Список смежности: adj[u] = список пар (v, вес)
        vector<vector<pair<int, int>>> adj(n);
        
        for (int i = 0; i < m; i++) {
            int u, v, w;
            scanf("%d %d %d", &u, &v, &w);
            adj[u].push_back({v, w});
            adj[v].push_back({u, w});  // неориентированный граф
        }
        
        int start;
        scanf("%d", &start);
        
        // Массив расстояний
        vector<int> dist(n, INF);
        dist[start] = 0;
        
        // Очередь с приоритетом: (расстояние, вершина)
        // priority_queue по умолчанию — max-heap, поэтому используем отрицательные расстояния
        // или pair с greater для min-heap
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
        pq.push({0, start});
        
        // Алгоритм Дейкстры
        while (!pq.empty()) {
            auto [d, v] = pq.top();
            pq.pop();
            
            // Если уже нашли более короткий путь — пропускаем
            if (d > dist[v]) {
                continue;
            }
            
            // Проходим по всем соседям
            for (auto& [u, w] : adj[v]) {
                int new_dist = d + w;
                if (new_dist < dist[u]) {
                    dist[u] = new_dist;
                    pq.push({new_dist, u});
                }
            }
        }
        
        // Выводим расстояния
        for (int i = 0; i < n; i++) {
            if (i > 0) printf(" ");
            printf("%d", dist[i]);
        }
        printf("\n");
        
        // Освобождаем память
        adj.clear();
        adj.shrink_to_fit();
        dist.clear();
        dist.shrink_to_fit();
    }
    
    return 0;
}