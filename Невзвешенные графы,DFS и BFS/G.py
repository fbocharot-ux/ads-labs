def dfs(v):
    visited[v] = True
    for w in graph[v]:
        if not visited[w]:
            dfs(w)


n, m = map(int, input().split())
graph = {i + 1: set() for i in range(n)}

for _ in range(m):
    u, v = map(int, input().split())
    graph[u].add(v)
    graph[v].add(u)

if m != n - 1:
    print('NO')
else:
    visited = [False] * (n + 1)
    dfs(1)
    if sum(visited) == n:
        print('YES')
    else:
        print('NO')