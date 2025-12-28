# Завдання 1

import random

class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if not node:
            return Node(key)
        if key < node.val:
            node.left = self._insert(node.left, key)
        else:
            node.right = self._insert(node.right, key)
        return node

def find_max(root):
    if root is None:
        return None
    current = root
    while current.right:
        current = current.right
    return current.val

def print_tree(node, level=0, prefix="Root: "):
    if node is not None:
        print(" " * (level * 4) + prefix + str(node.val))
        if node.left:
            print_tree(node.left, level + 1, "L--- ")
        if node.right:
            print_tree(node.right, level + 1, "R--- ")

tree = BST()
values = [10, 5, 20, 3, 7, 15, 30]

for val in values:
    tree.insert(val)

print("Предвстановлене дерево:")
print(f"Значення: {values}")
print("Структура:")
print_tree(tree.root)
max_value = find_max(tree.root)
print(f"Найбільше значення: {max_value}")

print("\n" + "="*50 + "\n")

tree2 = BST()
random_values = random.sample(range(1, 100), 10)

for val in random_values:
    tree2.insert(val)

print("Випадкове дерево:")
print(f"Значення: {random_values}")
print("Структура:")
print_tree(tree2.root)
max_value2 = find_max(tree2.root)
print(f"Найбільше значення: {max_value2}")
