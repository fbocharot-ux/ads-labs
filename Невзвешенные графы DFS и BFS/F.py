def dfs(v):
    color[v] = 'gray'
    for w in graph[v]:
        if color[w] == 'white':
            if dfs(w):
                return True
        elif color[w] == 'gray':
            return True
    color[v] = 'black'
    return False


n = int(input())
matrix = [[int(i) for i in input().split()] for _ in range(n)]

graph = {i + 1: set() for i in range(n)}
for i in range(n):
    for j in range(n):
        if matrix[i][j] == 1:
            graph[i + 1].add(j + 1)

color = ['white'] * (n + 1)
ans = 0

for v in range(1, n + 1):
    if color[v] == 'white':
        if dfs(v):
            ans = 1
            break

print(ans)