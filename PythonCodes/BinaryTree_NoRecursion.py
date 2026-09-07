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


def inorder(root):
    if root is None:
        return

    current = root
    while current is not None:
        if current.left is None:
            print(current.data, end=" ")
            current = current.right
        else:
            # Find the inorder predecessor of current
            pre = current.left
            while pre.right is not None and pre.right != current:
                pre = pre.right

            # Make current the right child of its inorder predecessor
            if pre.right is None:
                pre.right = current
                current = current.left
            # Revert the changes to restore the original tree structure
            else:
                pre.right = None
                print(current.data, end=" ")
                current = current.right


def preorder(root):
    if root is None:
        return

    current = root
    while current is not None:
        if current.left is None:
            print(current.data, end=" ")
            current = current.right
        else:
            pre = current.left
            while pre.right is not None and pre.right != current:
                pre = pre.right

            if pre.right is None:
                print(current.data, end=" ")
                pre.right = current
                current = current.left
            else:
                pre.right = None
                current = current.right


def main():
    print("----CREATE BINARY TREE----")
    root = create_tree()

    choice = 0
    while choice != 3:
        print("\n\n ----Binary Tree Menu----")
        print("1.Inorder Traversal")
        print("2.Preorder Traversal")
        print("3.Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid! Enter a valid number.")
            continue

        if choice == 1:
            print("Inorder Traversal:     ", end="")
            inorder(root)
            print()
        elif choice == 2:
            print("Preorder Traversal:    ", end="")
            preorder(root)
            print()
        elif choice == 3:
            print("\nExiting Program...")
        else:
            print("Invalid! Try again.")


if __name__ == "__main__":
    main()
