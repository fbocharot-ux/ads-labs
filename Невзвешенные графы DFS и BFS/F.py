def dfs(v):
    global cycle
    color[v] = 'gray'
    for u in graph[v]:
        if color[u] == 'white':
            dfs(u)
        if color[u] == 'gray':
            cycle = True
    color[v] = 'black'


n = int(input())
a = []
for i in range(n):
    a.append(list(map(int, input().split())))

graph = {i + 1: set() for i in range(n)}
for i in range(n):
    for j in range(n):
        if a[i][j] == 1:
            graph[i + 1].add(j + 1)

color = ['white'] * (n + 1)
cycle = False

for v in range(1, n + 1):
    if color[v] == 'white':
        dfs(v)

if cycle:
    print(1)
else:
    print(0)
