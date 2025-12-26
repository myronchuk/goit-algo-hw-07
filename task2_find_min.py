class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


def find_min(root):
    """
    Знаходить найменше значення у двійковому дереві пошуку. 
    У BST найменше значення завжди знаходиться в крайньому лівому вузлі. 
    
    :param root:  Корінь дерева
    :return: Найменше значення в дереві
    """
    if root is None: 
        return None
    
    # У BST найменший елемент завжди зліва
    current = root
    while current.left is not None:
        current = current.left
    
    return current.val


# Альтернативний рекурсивний підхід
def find_min_recursive(root):
    """
    Рекурсивна версія пошуку найменшого значення.
    """
    if root is None:
        return None
    
    if root.left is None:
        return root.val
    
    return find_min_recursive(root. left)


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
    
    print(f"Найменше значення в дереві (ітеративно): {find_min(root)}")
    print(f"Найменше значення в дереві (рекурсивно): {find_min_recursive(root)}")