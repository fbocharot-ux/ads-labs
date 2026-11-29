from collections import deque

INF = float('inf')

n = int(input())
matrix = [[int(i) for i in input().split()] for _ in range(n)]

graph = {i: set() for i in range(n)}
for i in range(n):
    for j in range(n):
        if matrix[i][j] == 1:
            graph[i].add(j)

start, end = map(int, input().split())
start -= 1
end -= 1

dist = [INF] * n
dist[start] = 0
pred = [-1] * n
q = deque([start])

while q:
    node = q.popleft()
    for neighbor in graph[node]:
        if dist[neighbor] == INF:
            dist[neighbor] = dist[node] + 1
            pred[neighbor] = node
            q.append(neighbor)

if dist[end] == INF:
    print(-1)
elif dist[end] == 0:
    print(0)
else:
    print(dist[end])
    path = []
    ver = end
    while ver != -1:
        path.append(ver + 1)
        ver = pred[ver]
    print(*path[::-1])