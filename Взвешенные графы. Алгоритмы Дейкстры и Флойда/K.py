n, e = map(int, input().split())
e -= 1
m = int(input())

graph = [[] for _ in range(n)]
for _ in range(m):
    row = list(map(int, input().split()))
    k = row[0]
    stops = row[1:]
    for j in range(k - 1):
        u = stops[2 * j] - 1
        t_dep = stops[2 * j + 1]
        v = stops[2 * j + 2] - 1
        t_arr = stops[2 * j + 3]
        graph[u].append((t_dep, v, t_arr))

visited = [False] * n
dist = [float('inf')] * n
dist[0] = 0

for _ in range(n):
    min_time = 10**9
    min_index = -1
    for i in range(n):
        if not visited[i] and dist[i] < min_time:
            min_time = dist[i]
            min_index = i

    if min_index == -1:
        break

    visited[min_index] = True

    for t_dep, to, t_arr in graph[min_index]:
        if dist[min_index] <= t_dep and t_arr < dist[to]:
            dist[to] = t_arr

print(dist[e] if dist[e] != float('inf') else -1)
