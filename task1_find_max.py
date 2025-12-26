class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


def find_max(root):
    """
    Знаходить найбільше значення у двійковому дереві пошуку.
    У BST найбільше значення завжди знаходиться в крайньому правому вузлі.
    
    : param root:  Корінь дерева
    :return:  Найбільше значення в дереві
    """
    if root is None:
        return None
    
    # У BST найбільший елемент завжди справа
    current = root
    while current.right is not None:
        current = current.right
    
    return current.val


# Альтернативний рекурсивний підхід
def find_max_recursive(root):
    """
    Рекурсивна версія пошуку найбільшого значення.
    """
    if root is None: 
        return None
    
    if root.right is None:
        return root. val
    
    return find_max_recursive(root.right)


# Тестування
if __name__ == "__main__": 
    # Створюємо дерево: 
    #       10
    #      /  \
    #     5    15
    #    / \     \
    #   3   7    20
    
    root = Node(10)
    root.left = Node(5)
    root.right = Node(15)
    root.left.left = Node(3)
    root.left.right = Node(7)
    root.right.right = Node(20)
    
    print(f"Найбільше значення в дереві (ітеративно): {find_max(root)}")
    print(f"Найбільше значення в дереві (рекурсивно): {find_max_recursive(root)}")