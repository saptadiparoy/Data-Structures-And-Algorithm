n = int(input())

graph = []
for i in range(n):
    graph.append(list(map(int, input().split())))

start = int(input())

visited = [False] * n
stack = [start]

print("DFS Traversal:")

while stack:
    vertex = stack.pop()

    if not visited[vertex]:
        visited[vertex] = True
        print(vertex, end=" ")

        for i in range(n - 1, -1, -1):
            if graph[vertex][i] == 1 and not visited[i]:
                stack.append(i)

print()