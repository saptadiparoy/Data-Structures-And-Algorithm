n = int(input())
e = int(input())

graph = [[] for i in range(n)]

for i in range(e):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

start = int(input())

visited = [False] * n
queue = [start]
visited[start] = True

print("BFS Traversal:")

while queue:
    vertex = queue.pop(0)
    print(vertex, end=" ")

    for neighbor in graph[vertex]:
        if not visited[neighbor]:
            visited[neighbor] = True
            queue.append(neighbor)

print()
