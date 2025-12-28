# Завдання 2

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

def find_min(root):
    if root is None:
        return None
    current = root
    while current.left:
        current = current.left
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
min_value = find_min(tree.root)
print(f"Найменше значення: {min_value}")

print("\n" + "="*50 + "\n")

tree2 = BST()
random_values = random.sample(range(1, 100), 10)

for val in random_values:
    tree2.insert(val)

print("Випадкове дерево:")
print(f"Значення: {random_values}")
print("Структура:")
print_tree(tree2.root)
min_value2 = find_min(tree2.root)
print(f"Найменше значення: {min_value2}")
