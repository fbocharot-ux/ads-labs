from collections import deque
INF = float('inf')
n = int(input())
x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())

x1 -= 1
y1 -= 1
x2 -= 1
y2 -= 1

moves = [
    (-2, -1), (-2, 1),
    (-1, -2), (-1, 2),
    (1, -2), (1, 2),
    (2, -1), (2, 1)
]

dist = [[INF] * n for _ in range(n)]
pred = [[-1] * n for _ in range(n)]

dist[x1][y1] = 0
q = deque([(x1, y1)])

while q:
    x, y = q.popleft()
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < n and 0 <= ny < n and dist[nx][ny] == INF:
            dist[nx][ny] = dist[x][y] + 1
            pred[nx][ny] = (x, y)
            q.append((nx, ny))

print(dist[x2][y2])

path = []
cur = (x2, y2)
while cur != -1:
    cx, cy = cur
    path.append((cx + 1, cy + 1))
    cur = pred[cx][cy]

for px, py in path[::-1]:
    print(px, py)