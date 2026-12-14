def floyd_warshall(graph, n):
    INF = float('inf')
    dist = [[INF] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            if graph[i][j] != -1:
                dist[i][j] = graph[i][j]
        dist[i][i] = 0

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] != INF and dist[k][j] != INF:
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    return dist


n, s, t = map(int, input().split())
graph = [list(map(int, input().split())) for _ in range(n)]

dist = floyd_warshall(graph, n)
ans = dist[s - 1][t - 1]

print(ans if ans != float('inf') else -1)