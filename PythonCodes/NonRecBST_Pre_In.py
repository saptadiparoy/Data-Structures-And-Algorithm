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

def inorder(root):
    stack = []
    current = root

    print("Inorder Traversal:")

    while current or stack:
        while current:
            stack.append(current)
            current = current.left

        current = stack.pop()
        print(current.data)
        current = current.right

def preorder(root):
    if root is None:
        return

    stack = [root]
    print("Preorder Traversal:")

    while stack:
        current = stack.pop()
        print(current.data)

        if current.right:
            stack.append(current.right)
        if current.left:
            stack.append(current.left)

n = int(input())
root = None

for i in range(n):
    x = int(input())
    root = insert(root, x)

inorder(root)
preorder(root)
