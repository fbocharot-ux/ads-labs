n = int(input())
u = [[int(i) for i in input().split()] for i in range(n)]

sources = []
sinks = []

for j in range(n):
    if all(u[i][j] == 0 for i in range(n)):
        sources.append(j + 1)

for i in range(n):
    if all(u[i][j] == 0 for j in range(n)):
        sinks.append(i + 1)

print(len(sources))
for v in sources:
    print(v)

print(len(sinks))
for v in sinks:
    print(v)
