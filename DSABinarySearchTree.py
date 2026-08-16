from DSATreeNode import DSATreeNode

class BinarySearchTree:
    def __init__(self):
        self.root = None  # Start with an empty tree

    def insert(self, key, value):
        # Insert a new key (string) and value (integer) into the tree.
        if self.root is None:
            self.root = DSATreeNode(key, value)
        else:
            self._insert_recursively(self.root, key, value)

    def _insert_recursively(self, node, key, value):
        # Helper method to insert a key recursively
        if key < node._key:
            if node._left is None:
                node._left = DSATreeNode(key, value)
            else:
                self._insert_recursively(node._left, key, value)
        elif key > node._key:
            if node._right is None:
                node._right = DSATreeNode(key, value)
            else:
                self._insert_recursively(node._right, key, value)

    def find(self, key):
        # Find a key in the tree and return its value.
        return self._find_recursively(self.root, key)

    def _find_recursively(self, node, key):
         # Helper method to find a key recursively.
        if node is None:
            return None  # Key not found
        if key == node._key:
            return node._value  # Key found, return the value
        elif key < node._key:
            return self._find_recursively(node._left, key)  # Search left
        else:
            return self._find_recursively(node._right, key)  # Search right

    def delete(self, key):
        # Delete a key from the tree.
        self.root = self._delete_recursively(self.root, key)

    def _delete_recursively(self, node, key):
        # Helper method to delete a key recursively.
        if node is None:
            return node  # Key not found

        if key < node._key:
            node._left = self._delete_recursively(node._left, key)  # Go left
        elif key > node._key:
            node._right = self._delete_recursively(node._right, key)  # Go right
        else:
            # Node with the key found
            if node._left is None:
                return node._right  # Replace with right child
            elif node._right is None:
                return node._left  # Replace with left child

            # Node with two children: get the inorder successor
            min_larger_node = self._get_minimum(node._right)
            node._key = min_larger_node._key  # Replace key
            node._value = min_larger_node._value  # Replace value
            node._right = self._delete_recursively(node._right, min_larger_node._key)  # Delete successor

        return node

    def _get_minimum(self, node):
        # Get the minimum key in the tree.
        while node._left is not None:
            node = node._left
        return node

    def display(self):
         # Display the tree in-order.
        return self._in_order(self.root)

    def _in_order(self, node):
        # Helper method for in-order traversal.
        result = []
        if node is not None:
            result.extend(self._in_order(node._left))
            result.append((node._key, node._value))  # Key is a string, Value is an integer
            result.extend(self._in_order(node._right))
        return result

    def preorder(self):
        # Return the preorder traversal of the tree.
        return self._preorder(self.root)

    def _preorder(self, node):
        # Helper method for preorder traversal.
        result = []
        if node is not None:
            result.append((node._key, node._value))
            result.extend(self._preorder(node._left))
            result.extend(self._preorder(node._right))
        return result

    def postorder(self):
        # Return the postorder traversal of the tree.
        return self._postorder(self.root)

    def _postorder(self, node):
        # Helper method for postorder traversal.
        result = []
        if node is not None:
            result.extend(self._postorder(node._left))
            result.extend(self._postorder(node._right))
            result.append((node._key, node._value))
        return result

    # Implementing minIter() method
    def minIter(self):
        # Iteratively find the minimum key in the tree.
        if self.root is None:
            return None
        curNode = self.root
        while curNode._left is not None:
            curNode = curNode._left
        return curNode._key

    # Implementing maxIter() method
    def maxIter(self):
        # Iteratively find the maximum key in the tree.
        if self.root is None:
            return None
        curNode = self.root
        while curNode._right is not None:
            curNode = curNode._right
        return curNode._key

    # Implementing height() method
    def height(self):
        # Return the height of the tree.
        return self._height_recursively(self.root)

    def _height_recursively(self, node):
        # Helper method to find the height of the tree recursively.
        if node is None:
            return -1  # Height of an empty tree is -1
        left_height = self._height_recursively(node._left)
        right_height = self._height_recursively(node._right)
        return 1 + max(left_height, right_height)

    # Implementing balance() method
    def balance(self):
        # Return the balance of the tree as the height difference between the left and right subtrees.
        if self.root is None:
            return 0
        left_height = self._height_recursively(self.root._left)
        right_height = self._height_recursively(self.root._right)
        return left_height - right_height

if __name__ == "__main__":
    bst = BinarySearchTree()

    while True:
        print("\nBinary Search Tree Operations Menu:")
        print("1. Add node")
        print("2. Delete node")
        print("3. Display tree")
        print("4. Find node")
        print("5. Find min and max")
        print("6. Get height and balance")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == '1':
            key = input("Enter the key (string): ")
            value = int(input("Enter the value (integer): "))
            bst.insert(key, value)
            print(f"Node with key '{key}' and value '{value}' added.")
        elif choice == '2':
            key = input("Enter the key to delete: ")
            bst.delete(key)
            print(f"Node with key '{key}' deleted.")
        elif choice == '3':
            print("\nChoose the order of traversal:")
            print("1. In-order")
            print("2. Pre-order")
            print("3. Post-order")
            traversal_choice = input("Enter your choice (1-3): ")
            if traversal_choice == '1':
                print("In-order traversal:", bst.display())
            elif traversal_choice == '2':
                print("Pre-order traversal:", bst.preorder())
            elif traversal_choice == '3':
                print("Post-order traversal:", bst.postorder())
            else:
                print("Invalid traversal choice.")
        elif choice == '4':
            key = input("Enter the key to find: ")
            found_value = bst.find(key)
            if found_value is not None:
                print(f"Found key '{key}' with value: {found_value}")
            else:
                print(f"Key '{key}' not found.")
        elif choice == '5':
            print(f"Minimum key in BST: {bst.minIter()}")
            print(f"Maximum key in BST: {bst.maxIter()}")
        elif choice == '6':
            print(f"Height of the BST: {bst.height()}")
            print(f"Balance of the BST: {bst.balance()}%")
        elif choice == '7':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 7.")
