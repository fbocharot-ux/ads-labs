n = int(input())
dist = [list(map(int, input().split())) for _ in range(n)]

for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

has_neg_cycle = False
for i in range(n):
    if dist[i][i] < 0:
        has_neg_cycle = True
        break

if has_neg_cycle:
    print(-1)
else:
    ans = float('inf')
    for i in range(n):
        for j in range(n):
            if i != j and dist[i][j] < ans:
                ans = dist[i][j]
    print(ans)
