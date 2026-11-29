n = int(input())
u = [[int(i) for i in input().split()] for i in range(n)]

ans = 'YES'
for i in range(n):
    if u[i][i] != 0:
        ans = 'NO'
    for j in range(i + 1, n):
        if u[i][j] != u[j][i]:
            ans = 'NO'

print(ans)
