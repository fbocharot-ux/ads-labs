n = int(input())
d, v = map(int, input().split())
d -= 1
v -= 1
r = int(input())

graph = [[] for _ in range(n)]
for _ in range(r):
    u, t_dep, to, t_arr = map(int, input().split())
    graph[u - 1].append((t_dep, to - 1, t_arr))

visited = [False] * n
dist = [float('inf')] * n
dist[d] = 0

for _ in range(n):
    min_time = float('inf')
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

print(dist[v] if dist[v] != float('inf') else -1)