def dfs(start):
    visited[start] = True
    for v in range(n):
        if w[start][v] == 1 and not visited[v]:
            dfs(v)


n, s = map(int, input().split())
w = [[int(i) for i in input().split()] for _ in range(n)]

visited = [False] * n
dfs(s - 1)

print(sum(visited))