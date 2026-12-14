INF = float('inf')
n, m = map(int, input().split())

dist = [[INF] * n for _ in range(n)]
for i in range(n):
    dist[i][i] = 0

for _ in range(m):
    s, e, l = map(int, input().split())
    s -= 1
    e -= 1
    if l < dist[s][e]:
        dist[s][e] = l
        dist[e][s] = l


for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k] != INF and dist[k][j] != INF:
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

best_building = 0
min_max_dist = INF

for i in range(n):
    cur_max = max(dist[i])
    if cur_max < min_max_dist:
        min_max_dist = cur_max
        best_building = i

print(best_building + 1)