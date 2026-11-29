n, m = map(int, input().split())
a = [[0 for _ in range(n)] for _ in range(n)]

for _ in range(m):
    edge = list(map(int, input().split()))
    a[edge[0] - 1][edge[1] - 1] = 1
    a[edge[1] - 1][edge[0] - 1] = 1

ans = 'YES'
for i in range(n):
    for j in range(i + 1, n):
        if a[i][j] == 0:
            ans = 'NO'

print(ans)