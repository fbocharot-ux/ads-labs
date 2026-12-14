import heapq

INF = 2009000999


def dijkstra(graph, start):
    dist = {node: INF for node in graph}
    dist[start] = 0
    pq = [(0, start)]

    while pq:
        cur_dist, cur_vertex = heapq.heappop(pq)

        if dist[cur_vertex] < cur_dist:
            continue

        for neighbor, weight in graph[cur_vertex].items():
            d = cur_dist + weight
            if d < dist[neighbor]:
                dist[neighbor] = d
                heapq.heappush(pq, (d, neighbor))

    return dist


num = int(input())
for _ in range(num):
    line = input().split()
    while not line:
        line = input().split()
    n, m = map(int, line)

    graph = {i: {} for i in range(n)}
    for _ in range(m):
        u, v, w = map(int, input().split())
        if v not in graph[u] or w < graph[u][v]:
            graph[u][v] = w
            graph[v][u] = w

    start = int(input())
    print(*dijkstra(graph, start).values())
    del graph