from DSATreeNode import DSATreeNode

class DSABinarySearchTree:
    def __init__(self):
        self._root = None  # Start with an empty tree

    def find(self, key):
        """
        Find a node with the given key.
        """
        return self._find(self._root, key)

    def _find(self, node, key):
        if node is None:
            return None
        if key == node._key:
            return node
        elif key < node._key:
            return self._find(node._left, key)
        else:
            return self._find(node._right, key)

    def insert(self, key, value):
        """
        Insert a new node with the given key and value.
        """
        self._root = self._insert(self._root, key, value)

    def _insert(self, node, key, value):
        if node is None:
            return DSATreeNode(key, value)
        if key < node._key:
            node._left = self._insert(node._left, key, value)
        elif key > node._key:
            node._right = self._insert(node._right, key, value)
        else:
            # Update the value if key already exists
            node._value = value
        return node

    def delete(self, key):
        """
        Delete a node with the given key.
        """
        self._root = self._delete(self._root, key)

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node._key:
            node._left = self._delete(node._left, key)
        elif key > node._key:
            node._right = self._delete(node._right, key)
        else:
            # Node with the key found
            if node._left is None:
                return node._right
            elif node._right is None:
                return node._left

            # Node with two children
            min_larger_node = self._get_minimum(node._right)
            node._key, node._value = min_larger_node._key, min_larger_node._value
            node._right = self._delete(node._right, min_larger_node._key)
        
        return node

    def _get_minimum(self, node):
        while node._left is not None:
            node = node._left
        return node

    def display(self):
        """
        Display the tree in pre-order traversal.
        """
        return self._pre_order(self._root, "")

    def _pre_order(self, node, result):
        if node is not None:
            result += str(node) + "\n"
            result = self._pre_order(node._left, result)
            result = self._pre_order(node._right, result)
        return result

    def height(self):
        """
        Get the height of the tree.
        """
        return self._height(self._root)

    def _height(self, node):
        if node is None:
            return -1
        left_height = self._height(node._left)
        right_height = self._height(node._right)
        return 1 + max(left_height, right_height)

# Test harness code
if __name__ == "__main__":
    bst = DSABinarySearchTree()
    bst.insert(10, "ten")
    bst.insert(5, "five")
    bst.insert(15, "fifteen")
    bst.insert(7, "seven")

    print("BST after insertions:")
    print(bst.display())

    print("Finding key 7:")
    node = bst.find(7)
    print(node)

    print("Deleting key 5:")
    bst.delete(5)

    print("BST after deletion:")
    print(bst.display())

    print(f"Height of the BST: {bst.height()}")
