class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def insert(root, data):
    if root is None:
        return Node(data)

    if data < root.data:
        root.left = insert(root.left, data)
    else:
        root.right = insert(root.right, data)

    return root

def level_order(root):
    if root is None:
        return

    queue = [root]

    while queue:
        current = queue.pop(0)
        print(current.data, end=" ")

        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)

def mirror(root):
    if root:
        root.left, root.right = root.right, root.left
        mirror(root.left)
        mirror(root.right)

def height(root):
    if root is None:
        return 0

    return 1 + max(height(root.left), height(root.right))

def leaves(root):
    if root:
        if root.left is None and root.right is None:
            print(root.data, end=" ")
        leaves(root.left)
        leaves(root.right)

n = int(input())
values = list(map(int, input().split()))

root = None
for x in values:
    root = insert(root, x)

print("Original BST:")
level_order(root)

print("\nHeight:", height(root))
print("Leaf Nodes:", end=" ")
leaves(root)

mirror(root)

print("\nNew Tree (Mirror):")
level_order(root)
print()
