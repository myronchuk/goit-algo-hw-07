class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


def sum_tree(root):
    """
    Знаходить суму всіх значень у двійковому дереві пошуку.
    Використовує рекурсивний обхід дерева.
    
    : param root: Корінь дерева
    :return:  Сума всіх значень в дереві
    """
    if root is None:
        return 0
    
    # Сума = значення поточного вузла + сума лівого піддерева + сума правого піддерева
    return root.val + sum_tree(root.left) + sum_tree(root.right)


# Альтернативний ітеративний підхід з використанням стеку
def sum_tree_iterative(root):
    """
    Ітеративна версія обчислення суми значень дерева.
    Використовує стек для обходу дерева.
    """
    if root is None: 
        return 0
    
    total = 0
    stack = [root]
    
    while stack:
        node = stack.pop()
        total += node.val
        
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    
    return total


# Тестування
if __name__ == "__main__":
    # Створюємо дерево: 
    #       10
    #      /  \
    #     5    15
    #    / \     \
    #   3   7    20
    # Сума:  10 + 5 + 15 + 3 + 7 + 20 = 60
    
    root = Node(10)
    root.left = Node(5)
    root.right = Node(15)
    root.left.left = Node(3)
    root.left.right = Node(7)
    root.right.right = Node(20)
    
    print(f"Сума всіх значень в дереві (рекурсивно): {sum_tree(root)}")
    print(f"Сума всіх значень в дереві (ітеративно): {sum_tree_iterative(root)}")