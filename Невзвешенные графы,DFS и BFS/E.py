def dfs(start):
    stack = [start]
    visited[start] = True
    while stack:
        v = stack.pop()
        comp.append(v)
        for w in graph[v]:
            if not visited[w]:
                visited[w] = True
                stack.append(w)


n, m = map(int, input().split())
graph = {i + 1: set() for i in range(n)}

for _ in range(m):
    u, v = map(int, input().split())
    graph[u].add(v)
    graph[v].add(u)

visited = [False] * (n + 1)
components = []

for v in range(1, n + 1):
    if not visited[v]:
        comp = []
        dfs(v)
        components.append(comp)

print(len(components))
for comp in components:
    print(len(comp))
    print(*comp)