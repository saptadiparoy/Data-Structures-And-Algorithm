class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def create_tree():
    val = int(input("Enter value (-1 for no node): "))
    if val == -1:
        return None

    root = Node(val)

    print(f"Enter left child of {val}")
    root.left = create_tree()

    print(f"Enter right child of {val}")
    root.right = create_tree()

    return root


def preorder(root):
    # Root -> Left -> Right
    if root is None:
        return
    print(root.data, end=" ")
    preorder(root.left)
    preorder(root.right)


def postorder(root):
    # Left -> Right -> Root
    if root is None:
        return
    postorder(root.left)
    postorder(root.right)
    print(root.data, end=" ")

def inorder(root):
    if root is None:
        return
    inorder(root.left)
    print(root.data, end= " ")
    inorder(root.right)


# Driver code
if __name__ == "__main__":
    root = create_tree()

    print("\nPreorder traversal:  ", end="")
    preorder(root)
    print()
 
    print("\nInorder Traversal:  ", end="")
    inorder(root)
    print()

    print("\nPostorder traversal: ", end="")
    postorder(root)
    print()