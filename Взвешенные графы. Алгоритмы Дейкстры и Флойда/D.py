def dijkstra(graph, start, end):
    n = len(graph)
    visited = [False] * n
    dist = [float('inf')] * n
    dist[start] = 0

    for _ in range(n):
        min_dist = float('inf')
        min_index = -1
        for i in range(n):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                min_index = i

        if min_index == -1:
            break

        visited[min_index] = True

        for i in range(n):
            if graph[min_index][i] >= 0:
                new_dist = dist[min_index] + graph[min_index][i]
                if new_dist < dist[i]:
                    dist[i] = new_dist

    return dist[end] if dist[end] != float('inf') else -1


n = int(input())
cost = list(map(int, input().split()))
m = int(input())

graph = [[-1] * n for _ in range(n)]
for i in range(n):
    graph[i][i] = 0

for _ in range(m):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    graph[u][v] = cost[u]
    graph[v][u] = cost[v]  
print(dijkstra(graph, 0, n - 1))