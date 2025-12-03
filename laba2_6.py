from collections import deque
import random
import math
import sys
from typing import List, Tuple, Optional

#  Базовый класс BST

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.parent = None

class BST:
    def __init__(self):
        self.root = None
    
    def search(self, key):
        return self._search_recursive(self.root, key)
    
    def _search_recursive(self, node, key):
        if node is None or node.key == key:
            return node
        if key < node.key:
            return self._search_recursive(node.left, key)
        return self._search_recursive(node.right, key)
    
    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            return True
        
        # Итеративная вставка для избежания переполнения стека
        current = self.root
        parent = None
        
        while current is not None:
            parent = current
            if key == current.key:
                return False  # Дубликат
            elif key < current.key:
                current = current.left
            else:
                current = current.right
        
        # Создаем новый узел
        new_node = Node(key)
        new_node.parent = parent
        
        # Присоединяем к родителю
        if key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node
        
        return True
    
    def insert_random(self, n, min_val=1, max_val=100):
        if n <= 0:
            return []
        
        inserted_keys = []
        for _ in range(n):
            key = random.randint(min_val, max_val)
            if self.insert(key):
                inserted_keys.append(key)
        
        return inserted_keys
    
    def delete(self, key):
        node = self.search(key)
        if node is None:
            return False
        
        # Итеративное удаление
        if node.left is None:
            self._transplant(node, node.right)
        elif node.right is None:
            self._transplant(node, node.left)
        else:
            # Находим минимальный элемент в правом поддереве
            successor = self._find_min(node.right)
            
            if successor.parent != node:
                self._transplant(successor, successor.right)
                successor.right = node.right
                successor.right.parent = successor
            
            self._transplant(node, successor)
            successor.left = node.left
            successor.left.parent = successor
        
        return True
    
    def _transplant(self, u, v):
        """Заменяет поддерево u на поддерево v"""
        if u.parent is None:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        
        if v is not None:
            v.parent = u.parent
    
    def find_max(self):
        if self.root is None:
            return None
        node = self.root
        while node.right:
            node = node.right
        return node.key
    
    def find_min(self):
        if self.root is None:
            return None
        node = self.root
        while node.left:
            node = node.left
        return node.key
    
    def _find_min(self, node):
        current = node
        while current.left:
            current = current.left
        return current
    
    def preorder_traversal(self):
        result = []
        self._preorder(self.root, result)
        return result
    
    def _preorder(self, node, result):
        if node:
            result.append(node.key)
            self._preorder(node.left, result)
            self._preorder(node.right, result)
    
    def inorder_traversal(self):
        result = []
        self._inorder(self.root, result)
        return result
    
    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.key)
            self._inorder(node.right, result)
    
    def postorder_traversal(self):
        result = []
        self._postorder(self.root, result)
        return result
    
    def _postorder(self, node, result):
        if node:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.key)
    
    def level_order_traversal(self):
        if not self.root:
            return []
        result = []
        queue = deque([self.root])
        while queue:
            node = queue.popleft()
            result.append(node.key)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result
    
    def height(self):
        """Вычисляет высоту дерева итеративно (без рекурсии)"""
        if self.root is None:
            return -1
        
        height = -1
        queue = deque([self.root])
        
        while queue:
            level_size = len(queue)
            height += 1
            
            for _ in range(level_size):
                node = queue.popleft()
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        
        return height
    
    def is_bst(self):
        return self._is_bst(self.root, float('-inf'), float('inf'))
    
    def _is_bst(self, node, min_val, max_val):
        if node is None:
            return True
        if node.key is None:
            return False
        if not (min_val < node.key < max_val):
            return False
        return (self._is_bst(node.left, min_val, node.key) and
                self._is_bst(node.right, node.key, max_val))
    
    def count_nodes(self):
        return self._count_nodes(self.root)
    
    def _count_nodes(self, node):
        if node is None:
            return 0
        return 1 + self._count_nodes(node.left) + self._count_nodes(node.right)
    
    def print_tree(self):
        if self.root is None:
            print("Дерево пустое")
            return
        
        print("\nВИЗУАЛИЗАЦИЯ ДЕРЕВА:")
        self._print_tree(self.root, "", True)
    
    def _print_tree(self, node, indent, last):
        if node:
            print(indent, end="")
            if last:
                print("└── ", end="")
                indent += "    "
            else:
                print("├── ", end="")
                indent += "│   "
            
            print(node.key)
            
            
            children = []
            if node.left:
                children.append(node.left)
            if node.right:
                children.append(node.right)
            
            # Рекурсивно печатаем детей с правильными флагами
            for i, child in enumerate(children):
                is_last = (i == len(children) - 1)
                self._print_tree(child, indent, is_last)

# АВЛ дерево 

class AVLNode(Node):
    def __init__(self, key):
        super().__init__(key)
        self.height = 1

class AVLTree(BST):
    def __init__(self):
        super().__init__()
    
    def _get_height(self, node):
        if node is None:
            return 0
        return node.height
    
    def _update_height(self, node):
        if node:
            # Используем итеративный расчет высоты для обновления
            left_height = self._get_height(node.left)
            right_height = self._get_height(node.right)
            node.height = 1 + max(left_height, right_height)
    
    def _get_balance(self, node):
        if node is None:
            return 0
        
        left_height = self._get_height(node.left)
        right_height = self._get_height(node.right)
        return left_height - right_height
    
    def _rotate_right(self, y):
        x = y.left
        T2 = x.right
        
        x.right = y
        y.left = T2
        
        if T2:
            T2.parent = y
        x.parent = y.parent
        y.parent = x
        
        self._update_height(y)
        self._update_height(x)
        
        return x
    
    def _rotate_left(self, x):
        y = x.right
        T2 = y.left
        
        y.left = x
        x.right = T2
        
        if T2:
            T2.parent = x
        y.parent = x.parent
        x.parent = y
        
        self._update_height(x)
        self._update_height(y)
        
        return y
    
    def _balance_node(self, node):
        self._update_height(node)
        balance = self._get_balance(node)
        
        if balance > 1 and self._get_balance(node.left) >= 0:
            return self._rotate_right(node)
        
        if balance < -1 and self._get_balance(node.right) <= 0:
            return self._rotate_left(node)
        
        if balance > 1 and self._get_balance(node.left) < 0:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        
        if balance < -1 and self._get_balance(node.right) > 0:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        
        return node
    
    def insert(self, key):
        """Рекурсивная вставка с балансировкой"""
        self.root = self._insert_avl(self.root, key)
        return True
    
    def _insert_avl(self, node, key):
        """Рекурсивная вставка с балансировкой"""
        # Обычная вставка BST
        if node is None:
            return AVLNode(key)
        
        if key < node.key:
            node.left = self._insert_avl(node.left, key)
            if node.left:
                node.left.parent = node
        elif key > node.key:
            node.right = self._insert_avl(node.right, key)
            if node.right:
                node.right.parent = node
        else:
            return node  # Дубликат
        
        # Обновляем высоту
        self._update_height(node)
        
        # Балансируем дерево
        return self._balance_node(node)
    
    def delete(self, key):
        """Удаление ключа из AVL дерева"""
        self.root = self._delete_avl(self.root, key)
        return True
    
    def _delete_avl(self, node, key):
        """Рекурсивное удаление с балансировкой"""
        if node is None:
            return None
        
        if key < node.key:
            node.left = self._delete_avl(node.left, key)
        elif key > node.key:
            node.right = self._delete_avl(node.right, key)
        else:
            # Найден узел для удаления
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            
            # Узел с двумя детьми: находим преемника
            temp = self._find_min(node.right)
            node.key = temp.key
            node.right = self._delete_avl(node.right, temp.key)
        
        if node is None:
            return node
        
        # Обновляем высоту
        self._update_height(node)
        
        # Балансируем дерево
        return self._balance_node(node)
    
    def _find_min(self, node):
        """Находит минимальный узел в поддереве"""
        current = node
        while current and current.left:
            current = current.left
        return current
    
    def _search_recursive(self, node, key):
        if node is None or node.key == key:
            return node
        if key < node.key:
            return self._search_recursive(node.left, key)
        return self._search_recursive(node.right, key)
    
    def is_avl(self):
        return self._check_avl(self.root)
    
    def _check_avl(self, node):
        if node is None:
            return True
        
        balance = self._get_balance(node)
        if abs(balance) > 1:
            return False
        
        return self._check_avl(node.left) and self._check_avl(node.right)
    
    def print_tree(self):
        if self.root is None:
            print("Дерево пустое")
            return
        
        print("\nВИЗУАЛИЗАЦИЯ АВЛ-ДЕРЕВА:")
        self._print_tree(self.root, "", True)

# Красно-черное дерево

class Color:
    RED = 0
    BLACK = 1

class RBNode(Node):
    def __init__(self, key):
        super().__init__(key)
        self.color = Color.RED

class RedBlackTree(BST):
    def __init__(self):
        super().__init__()
        
        self.NIL = RBNode(None)
        self.NIL.color = Color.BLACK
        self.NIL.left = self.NIL
        self.NIL.right = self.NIL
        self.NIL.parent = self.NIL
        self.root = self.NIL
    
    def is_bst(self):
        return self._is_bst_rb(self.root, float('-inf'), float('inf'))
    
    def _is_bst_rb(self, node, min_val, max_val):
        if node == self.NIL:
            return True
        if node.key is None:
            return True
        if not (min_val < node.key < max_val):
            return False
        return (self._is_bst_rb(node.left, min_val, node.key) and
                self._is_bst_rb(node.right, node.key, max_val))
    
    def _rotate_left(self, x):
        y = x.right
        x.right = y.left
        
        if y.left != self.NIL:
            y.left.parent = x
        
        y.parent = x.parent
        
        if x.parent == self.NIL:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        
        y.left = x
        x.parent = y
    
    def _rotate_right(self, y):
        x = y.left
        y.left = x.right
        
        if x.right != self.NIL:
            x.right.parent = y
        
        x.parent = y.parent
        
        if y.parent == self.NIL:
            self.root = x
        elif y == y.parent.right:
            y.parent.right = x
        else:
            y.parent.left = x
        
        x.right = y
        y.parent = x
    
    def _fix_insert(self, z):
        while z != self.root and z.parent.color == Color.RED:
            if z.parent == z.parent.parent.left:
                y = z.parent.parent.right
                
                if y.color == Color.RED:
                    z.parent.color = Color.BLACK
                    y.color = Color.BLACK
                    z.parent.parent.color = Color.RED
                    z = z.parent.parent
                else:
                    if z == z.parent.right:
                        z = z.parent
                        self._rotate_left(z)
                    
                    z.parent.color = Color.BLACK
                    z.parent.parent.color = Color.RED
                    self._rotate_right(z.parent.parent)
            else:
                y = z.parent.parent.left
                
                if y.color == Color.RED:
                    z.parent.color = Color.BLACK
                    y.color = Color.BLACK
                    z.parent.parent.color = Color.RED
                    z = z.parent.parent
                else:
                    if z == z.parent.left:
                        z = z.parent
                        self._rotate_right(z)
                    
                    z.parent.color = Color.BLACK
                    z.parent.parent.color = Color.RED
                    self._rotate_left(z.parent.parent)
        
        self.root.color = Color.BLACK
    
    def insert(self, key):
        z = RBNode(key)
        z.parent = self.NIL
        z.left = self.NIL
        z.right = self.NIL
        z.color = Color.RED
        
        y = self.NIL
        x = self.root
        
        while x != self.NIL:
            y = x
            if z.key < x.key:
                x = x.left
            else:
                x = x.right
        
        z.parent = y
        
        if y == self.NIL:
            self.root = z
        elif z.key < y.key:
            y.left = z
        else:
            y.right = z
        
        self._fix_insert(z)
        return True
    
    def _transplant(self, u, v):
        if u.parent == self.NIL:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent
    
    def _minimum(self, node):
        while node.left != self.NIL:
            node = node.left
        return node
    
    def _fix_delete(self, x):
        while x != self.root and x.color == Color.BLACK:
            if x == x.parent.left:
                w = x.parent.right
                
                if w.color == Color.RED:
                    w.color = Color.BLACK
                    x.parent.color = Color.RED
                    self._rotate_left(x.parent)
                    w = x.parent.right
                
             
                if w.left.color == Color.BLACK and w.right.color == Color.BLACK:
                    w.color = Color.RED
                    x = x.parent
                else:
                    if w.right.color == Color.BLACK:
                        w.left.color = Color.BLACK
                        w.color = Color.RED
                        self._rotate_right(w)
                        w = x.parent.right
                    
                    w.color = x.parent.color
                    x.parent.color = Color.BLACK
                    w.right.color = Color.BLACK
                    self._rotate_left(x.parent)
                    x = self.root
            else:
                w = x.parent.left
                
                if w.color == Color.RED:
                    w.color = Color.BLACK
                    x.parent.color = Color.RED
                    self._rotate_right(x.parent)
                    w = x.parent.left
                
                if w.right.color == Color.BLACK and w.left.color == Color.BLACK:
                    w.color = Color.RED
                    x = x.parent
                else:
                    if w.left.color == Color.BLACK:
                        w.right.color = Color.BLACK
                        w.color = Color.RED
                        self._rotate_left(w)
                        w = x.parent.left
                    
                    w.color = x.parent.color
                    x.parent.color = Color.BLACK
                    w.left.color = Color.BLACK
                    self._rotate_right(x.parent)
                    x = self.root
        
        x.color = Color.BLACK
    
    def delete(self, key):
        z = self.search(key)
        if z == self.NIL:
            return False
        
        y = z
        y_original_color = y.color
        
        if z.left == self.NIL:
            x = z.right
            self._transplant(z, z.right)
        elif z.right == self.NIL:
            x = z.left
            self._transplant(z, z.left)
        else:
            y = self._minimum(z.right)
            y_original_color = y.color
            x = y.right
            
            if y.parent == z:
                x.parent = y
            else:
                self._transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
            
            self._transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color
        
        if y_original_color == Color.BLACK:
            self._fix_delete(x)
        
        return True
    
    def search(self, key):
        node = self.root
        while node != self.NIL and key != node.key:
            if key < node.key:
                node = node.left
            else:
                node = node.right
        return node
    
    def inorder_traversal(self):
        result = []
        self._inorder_rb(self.root, result)
        return result
    
    def _inorder_rb(self, node, result):
        if node != self.NIL:
            self._inorder_rb(node.left, result)
            color_char = 'R' if node.color == Color.RED else 'B'
            result.append(f"{node.key}({color_char})")
            self._inorder_rb(node.right, result)
    
    def preorder_traversal(self):
        result = []
        self._preorder_rb(self.root, result)
        return result
    
    def _preorder_rb(self, node, result):
        if node != self.NIL:
            color_char = 'R' if node.color == Color.RED else 'B'
            result.append(f"{node.key}({color_char})")
            self._preorder_rb(node.left, result)
            self._preorder_rb(node.right, result)
    
    def postorder_traversal(self):
        result = []
        self._postorder_rb(self.root, result)
        return result
    
    def _postorder_rb(self, node, result):
        if node != self.NIL:
            self._postorder_rb(node.left, result)
            self._postorder_rb(node.right, result)
            color_char = 'R' if node.color == Color.RED else 'B'
            result.append(f"{node.key}({color_char})")
    
    def level_order_traversal(self):
        if self.root == self.NIL:
            return []
        result = []
        queue = deque([self.root])
        while queue:
            node = queue.popleft()
            color_char = 'R' if node.color == Color.RED else 'B'
            result.append(f"{node.key}({color_char})")
            if node.left != self.NIL:
                queue.append(node.left)
            if node.right != self.NIL:
                queue.append(node.right)
        return result
    
    def height(self):
        """Вычисляет высоту дерева итеративно (без рекурсии)"""
        if self.root == self.NIL:
            return -1
        
        height = -1
        queue = deque([self.root])
        
        while queue:
            level_size = len(queue)
            height += 1
            
            for _ in range(level_size):
                node = queue.popleft()
                if node.left != self.NIL:
                    queue.append(node.left)
                if node.right != self.NIL:
                    queue.append(node.right)
        
        return height
    
    def find_min(self):
        if self.root == self.NIL:
            return None
        node = self.root
        while node.left != self.NIL:
            node = node.left
        return node.key
    
    def find_max(self):
        if self.root == self.NIL:
            return None
        node = self.root
        while node.right != self.NIL:
            node = node.right
        return node.key
    
    def is_rb_tree(self):
        if self.root.color != Color.BLACK:
            return False, "Корень должен быть черным"
        
        if not self._check_red_black_property(self.root):
            return False, "У красного узла оба ребенка должны быть черными"
        
        black_height = self._check_black_height(self.root)
        if black_height == -1:
            return False, "Разное количество черных узлов на путях"
        
        return True, f"Высота по черным узлам: {black_height}"
    
    def _check_red_black_property(self, node):
        if node == self.NIL:
            return True
        if node.color == Color.RED:
            if node.left.color == Color.RED or node.right.color == Color.RED:
                return False
        return (self._check_red_black_property(node.left) and
                self._check_red_black_property(node.right))
    
    def _check_black_height(self, node):
        if node == self.NIL:
            return 1
        
        left_black = self._check_black_height(node.left)
        right_black = self._check_black_height(node.right)
        
        if left_black == -1 or right_black == -1 or left_black != right_black:
            return -1
        
        return left_black + (1 if node.color == Color.BLACK else 0)
    
    def count_nodes(self):
        return self._count_nodes_rb(self.root)
    
    def _count_nodes_rb(self, node):
        if node == self.NIL:
            return 0
        return 1 + self._count_nodes_rb(node.left) + self._count_nodes_rb(node.right)
    
    def print_tree(self):
        if self.root == self.NIL:
            print("Дерево пустое")
            return
        
        print("\nВИЗУАЛИЗАЦИЯ КРАСНО-ЧЕРНОГО ДЕРЕВА:")
        self._print_tree_rb(self.root, "", True)
    
    def _print_tree_rb(self, node, indent, last):
        if node != self.NIL:
            print(indent, end="")
            if last:
                print("└── ", end="")
                indent += "    "
            else:
                print("├── ", end="")
                indent += "│   "
            
            color_char = 'R' if node.color == Color.RED else 'B'
            print(f"{node.key}({color_char})")
            
            # Собираем детей (исключая NIL узлы)
            children = []
            if node.left != self.NIL:
                children.append(node.left)
            if node.right != self.NIL:
                children.append(node.right)
            
            # Рекурсивно печатаем детей с правильными флагами
            for i, child in enumerate(children):
                is_last = (i == len(children) - 1)
                self._print_tree_rb(child, indent, is_last)

# ЭКСПЕРИМЕНТАЛЬНЫЕ ИССЛЕДОВАНИЯ 

def generate_unique_keys(n: int, min_val: int = 1, max_val: int = 10000000) -> List[int]:
    """Генерирует n уникальных случайных ключей"""
    
    if max_val - min_val < n * 2:
        max_val = min_val + n * 10
    
    keys = set()
    while len(keys) < n:
        keys.add(random.randint(min_val, max_val))
    return list(keys)

def run_text_based_experiments():
    """Запуск экспериментов с выводом в текстовом виде"""
    
    print("\n" + "="*80)
    print("ЭКСПЕРИМЕНТАЛЬНЫЕ ИССЛЕДОВАНИЯ ВЫСОТЫ ДЕРЕВЬЕВ".center(80))
    print("="*80)
    
    random.seed(42)  
    
    # ЭКСПЕРИМЕНТ 1: BST со случайными ключами
    print("\n" + " ЭКСПЕРИМЕНТ 1: BST СО СЛУЧАЙНЫМИ КЛЮЧАМИ ".center(80, "#"))
    print("\n" + "-"*100)
    print(f"{'n':>10} | {'Сред.высота':>12} | {'log₂(n)':>10} | {'2log₂(n)':>10} | {'h/log₂(n)':>12} | {'Асимптотика':<15}")
    print("-"*100)
    
    
    bst_n_values = list(range(1000, 10001, 1000))  
    for n in bst_n_values:
        heights = []
        for _ in range(3):  
            tree = BST()
            keys = generate_unique_keys(n, 1, n*10)
            for key in keys:
                tree.insert(key)
            heights.append(tree.height())
        
        avg = sum(heights) / len(heights)
        log_n = math.log2(n) if n > 0 else 0
        ratio = avg / log_n if log_n > 0 else 0
        
        # Определяем асимптотику
        if ratio < 1.5:
            asymptote = "~log n"
        elif ratio < 3:
            asymptote = "~2log n"
        else:
            asymptote = ">3log n"
        
        print(f"{n:>10} | {avg:>12.2f} | {log_n:>10.2f} | {2*log_n:>10.2f} | {ratio:>12.2f} | {asymptote:<15}")
    
    # ЭКСПЕРИМЕНТ 2: AVL и RB со случайными ключами
    print("\n\n" + " ЭКСПЕРИМЕНТ 2: AVL и RB СО СЛУЧАЙНЫМИ КЛЮЧАМИ ".center(80, "#"))
    print("\n" + "-"*120)
    print(f"{'n':>10} | {'AVL выс.':>10} | {'RB выс.':>10} | {'log₂(n)':>10} | {'1.44log₂(n)':>12} | {'2log₂(n)':>10} | {'AVL/log':>10} | {'RB/log':>10}")
    print("-"*120)
    
    for i, n in enumerate([100, 200, 500, 1000, 2000, 5000]):
        # AVL
        avl_heights = []
        for _ in range(2):
            tree = AVLTree()
            keys = generate_unique_keys(n, 1, n*10)
            for key in keys:
                tree.insert(key)
            avl_heights.append(tree.height())
        avl_avg = sum(avl_heights) / len(avl_heights)
        
        # RB
        rb_heights = []
        for _ in range(2):
            tree = RedBlackTree()
            keys = generate_unique_keys(n, 1, n*10)
            for key in keys:
                tree.insert(key)
            rb_heights.append(tree.height())
        rb_avg = sum(rb_heights) / len(rb_heights)
        
        log_n = math.log2(n)
        avl_ratio = avl_avg / log_n if log_n > 0 else 0
        rb_ratio = rb_avg / log_n if log_n > 0 else 0
        
        print(f"{n:>10} | {avl_avg:>10.2f} | {rb_avg:>10.2f} | {log_n:>10.2f} | "
              f"{1.44*log_n:>12.2f} | {2*log_n:>10.2f} | {avl_ratio:>10.2f} | {rb_ratio:>10.2f}")
        
        
        if (i + 1) % 3 == 0 and i < len([100, 200, 500, 1000, 2000, 5000]) - 1:
            print(" " * 120)
    
    # ЭКСПЕРИМЕНТ 3: AVL и RB с отсортированными ключами
    print("\n\n" + " ЭКСПЕРИМЕНТ 3: AVL и RB С ОТСОРТИРОВАННЫМИ КЛЮЧАМИ ".center(80, "#"))
    print("\n" + "-"*90)
    print(f"{'n':>10} | {'AVL выс.':>10} | {'RB выс.':>10} | {'log₂(n)':>10} | {'n-1 (BST worst)':>15}")
    print("-"*90)
    
    for n in [100, 200, 500, 1000, 2000, 5000]:
        # AVL с отсортированными ключами
        tree_avl = AVLTree()
        for i in range(n):
            tree_avl.insert(i)
        avl_height = tree_avl.height()
        
        # RB с отсортированными ключами
        tree_rb = RedBlackTree()
        for i in range(n):
            tree_rb.insert(i)
        rb_height = tree_rb.height()
        
        log_n = math.log2(n)
        
        print(f"{n:>10} | {avl_height:>10} | {rb_height:>10} | {log_n:>10.2f} | {n-1:>15}")
    


# ГРАФИЧЕСКАЯ ЧАСТЬ 

def plot_experiments_with_matplotlib():
    """Построение трёх графиков с экспериментальными и теоретическими кривыми"""
    try:
        import matplotlib.pyplot as plt
        import numpy as np
        
        print("\n" + "="*80)
        print("ПОСТРОЕНИЕ ГРАФИКОВ С ИСПОЛЬЗОВАНИЕМ MATPLOTLIB".center(80))
        print("="*80)
        
        random.seed(42)
        
        
        import sys
        sys.setrecursionlimit(10000)
        
        
        sizes = list(range(100, 5001, 200)) 
        trials = 3  

        print(f"\nРазмеры деревьев: от {sizes[0]} до {sizes[-1]} с шагом {sizes[1]-sizes[0]}")
        print(f"Количество попыток на точку: {trials}")
        print("\n" + "-"*50)
        
        # Функция для получения высоты дерева
        def get_tree_height(keys, tree_class):
            tree = tree_class()
            for key in keys:
                tree.insert(key)
            return tree.height()
        
        # Эксперимент 1: BST со случайными ключами
        print("Эксперимент 1: BST со случайными ключами...")
        bst_heights_random = []
        for i, n in enumerate(sizes):
            heights = []
            for _ in range(trials):
                keys = generate_unique_keys(n, 1, n*10)
                h = get_tree_height(keys, BST)
                heights.append(h)
            bst_heights_random.append(np.mean(heights))
        print(" BST со случайными ключами завершен")
        
        # Эксперимент 2: AVL и RB со случайными ключами
        print("\nЭксперимент 2: AVL и RB со случайными ключами...")
        avl_heights_random = []
        rb_heights_random = []
        for i, n in enumerate(sizes):
            avl_heights = []
            rb_heights = []
            for _ in range(trials):
                keys = generate_unique_keys(n, 1, n*10)
                avl_h = get_tree_height(keys, AVLTree)
                rb_h = get_tree_height(keys, RedBlackTree)
                avl_heights.append(avl_h)
                rb_heights.append(rb_h)
            avl_heights_random.append(np.mean(avl_heights))
            rb_heights_random.append(np.mean(rb_heights))
        print(" AVL и RB со случайными ключами завершен")
        
        # Теоретические оценки
        theoretical_avl_upper = [1.44 * math.log2(n + 2) - 0.328 for n in sizes]
        theoretical_rb_upper = [2 * math.log2(n + 1) for n in sizes]
        
        # Эксперимент 3: AVL и RB с возрастающими ключами
        print("\nЭксперимент 3: AVL и RB с возрастающими ключами...")
        avl_heights_inc = []
        rb_heights_inc = []
        for i, n in enumerate(sizes):
            keys = list(range(1, n+1))
            avl_h = get_tree_height(keys, AVLTree)
            rb_h = get_tree_height(keys, RedBlackTree)
            avl_heights_inc.append(avl_h)
            rb_heights_inc.append(rb_h)
        print(" AVL и RB с возрастающими ключами завершен")
        
        print("\n" + "-"*50)
        print("Все данные собраны! Построение графиков...\n")
        
      
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # График 1: BST со случайными ключами (верхний левый)
        ax = axes[0, 0]
        ax.plot(sizes, bst_heights_random, 'b-', linewidth=2, label='BST случайные')
        ax.plot(sizes, [math.log2(n) for n in sizes], 'g--', linewidth=1.5, label='log₂(n)', alpha=0.7)
        ax.plot(sizes, [n-1 for n in sizes], 'r:', linewidth=1.5, label='n-1 (худший случай)', alpha=0.7)
        ax.set_title('BST: Высота vs Количество узлов (Случайные ключи)', fontsize=12, fontweight='bold')
        ax.set_xlabel('Количество узлов (n)', fontsize=11)
        ax.set_ylabel('Высота дерева', fontsize=11)
        ax.legend(fontsize=10)
        ax.grid(True, alpha=0.3)
        
        # График 2: AVL и RB со случайными ключами + теория (верхний правый)
        ax = axes[0, 1]
        ax.plot(sizes, avl_heights_random, 'g-', linewidth=2, label='AVL случайные')
        ax.plot(sizes, rb_heights_random, 'r-', linewidth=2, label='Красно-черные случайные')
        ax.plot(sizes, theoretical_avl_upper, 'g--', linewidth=1.5, label='AVL теоретическая верхняя граница', alpha=0.7)
        ax.plot(sizes, theoretical_rb_upper, 'r--', linewidth=1.5, label='RB теоретическая верхняя граница', alpha=0.7)
        ax.set_title('AVL и RB: Высота vs Количество узлов (Случайные ключи)', fontsize=12, fontweight='bold')
        ax.set_xlabel('Количество узлов (n)', fontsize=11)
        ax.set_ylabel('Высота дерева', fontsize=11)
        ax.legend(fontsize=9)
        ax.grid(True, alpha=0.3)
        
        # График 3: AVL и RB с возрастающими ключами + теория (нижний, занимает две колонки)
        ax = axes[1, 0]
        ax.plot(sizes, avl_heights_inc, 'g-', linewidth=2, label='AVL возрастающие')
        ax.plot(sizes, rb_heights_inc, 'r-', linewidth=2, label='Красно-черные возрастающие')
        ax.plot(sizes, theoretical_avl_upper, 'g--', linewidth=1.5, label='AVL теоретическая верхняя граница', alpha=0.7)
        ax.plot(sizes, theoretical_rb_upper, 'r--', linewidth=1.5, label='RB теоретическая верхняя граница', alpha=0.7)
        ax.set_title('AVL и RB: Высота vs Количество узлов (Возрастающие ключи)', fontsize=12, fontweight='bold')
        ax.set_xlabel('Количество узлов (n)', fontsize=11)
        ax.set_ylabel('Высота дерева', fontsize=11)
        ax.legend(fontsize=9)
        ax.grid(True, alpha=0.3)
        
        
        axes[1, 1].axis('off')
        
        plt.tight_layout()
        
        
        plt.savefig('tree_heights_comparison_ru.png', dpi=300, bbox_inches='tight')
        plt.savefig('tree_heights_comparison_ru.pdf', bbox_inches='tight')
        
        print(f" Графики успешно построены с {len(sizes)} точками\n")
  
        
        # Показываем графики
        plt.show()
        
        # Анализ асимптотики BST
        print("\n" + "="*80)
        print("АНАЛИЗ РЕЗУЛЬТАТОВ".center(80))
        print("="*80)
        
        print("\nЭкспериментальные данные для BST со случайными ключами:")
        print("n\tВысота\tlog₂(n)\th/log₂(n)")
        print("-"*40)
        
        # Выводим каждую 5-ю точку
        for i in range(0, len(sizes), 5):
            n = sizes[i]
            h = bst_heights_random[i]
            log_n = math.log2(n)
            ratio = h / log_n if log_n > 0 else 0
            print(f"{n}\t{h:.2f}\t{log_n:.2f}\t{ratio:.2f}")
        
        
    except ImportError:
        print("\n\n Matplotlib не установлен. Графики не будут построены.")
        print("Установите командой: python3 -m pip install matplotlib numpy\n")
    except Exception as e:
        print(f"\n\n✗ Ошибка при построении графиков: {e}\n")
        import traceback
        traceback.print_exc()

# ТЕСТИРОВАНИЕ 

def test_tree(tree_type, name):
    """Тестирование одного дерева"""
    
    print(f"ТЕСТ {name}")
    
    tree = tree_type()
    
    # Вставка случайных ключей
    n = random.randint(8, 12)
    min_val, max_val = 10, 50
    keys = []
    
    print(f"\n1. ВСТАВКА {n} СЛУЧАЙНЫХ КЛЮЧЕЙ:")
    for _ in range(n):
        key = random.randint(min_val, max_val)
        if tree.insert(key):
            keys.append(key)
    
    print(f"   Вставленные ключи: {sorted(keys)}")
    print(f"   Высота дерева: {tree.height()}")
    print(f"   Количество узлов: {tree.count_nodes()}")
    
    # Визуализация
    tree.print_tree()
    
    # Обходы
    print(f"\n2. ОБХОДЫ:")
    print(f"   Центрированный: {tree.inorder_traversal()}")
    print(f"   Прямой: {tree.preorder_traversal()}")
    print(f"   Обратный: {tree.postorder_traversal()}")
    print(f"   В ширину: {tree.level_order_traversal()}")
    
    # Поиск
    print(f"\n3. ПОИСК:")
    search_keys = [keys[0] if keys else 10, 99, random.randint(min_val, max_val)]
    for key in search_keys:
        if isinstance(tree, RedBlackTree):
            found = tree.search(key) != tree.NIL
        else:
            found = tree.search(key) is not None
        print(f"   Ключ {key}: {'Найден' if found else 'Не найден'}")
    
    # Удаление
    print(f"\n4. УДАЛЕНИЕ:")
    if keys:
        delete_keys = [keys[0], random.randint(min_val, max_val)]
        for key in delete_keys:
            success = tree.delete(key)
            print(f"   Удаление ключа {key}: {'Успешно' if success else 'Не удалось'}")
        
        print(f"   Высота после удаления: {tree.height()}")
        print(f"   Количество узлов после удаления: {tree.count_nodes()}")
        
        # Визуализация после удаления
        print(f"\n5. ВИЗУАЛИЗАЦИЯ ПОСЛЕ УДАЛЕНИЯ:")
        tree.print_tree()
    
    # Проверка свойств
    print(f"\n6. ПРОВЕРКА СВОЙСТВ:")
    if hasattr(tree, 'is_bst'):
        print(f"   BST свойство: {'Да' if tree.is_bst() else 'Нет'}")
    if hasattr(tree, 'is_avl'):
        print(f"   AVL свойство: {'Да' if tree.is_avl() else 'Нет'}")
    if hasattr(tree, 'is_rb_tree'):
        valid, msg = tree.is_rb_tree()
        print(f"   RB свойство: {'Да' if valid else 'Нет'} ({msg})")

def compare_trees():
    """Сравнение всех деревьев"""
    
    print("СРАВНЕНИЕ ДЕРЕВЬЕВ")
    
    # Генерируем общие ключи
    n = 15
    min_val, max_val = 1, 100
    common_keys = set()
    
    while len(common_keys) < n:
        common_keys.add(random.randint(min_val, max_val))
    
    common_keys = list(common_keys)
    
    print(f"\nОбщие ключи для всех деревьев ({n} шт.):")
    print(f"{sorted(common_keys)}")
    
    # Создаем деревья
    trees = [
        ("BST", BST()),
        ("AVL", AVLTree()),
        ("RB-Tree", RedBlackTree())
    ]
    
    # Вставляем ключи
    for name, tree in trees:
        for key in common_keys:
            tree.insert(key)
    
    # Выводим сравнение
    print(f"\n{'Дерево':<12} {'Высота':<8} {'Узлов':<8} {'Сбалансировано':<15}")
    
    for name, tree in trees:
        height = tree.height()
        nodes = tree.count_nodes()
        
        if name == "BST":
            balanced = "N/A"
        elif name == "AVL":
            balanced = "Да" if tree.is_avl() else "Нет"
        else:
            valid, _ = tree.is_rb_tree()
            balanced = "Да" if valid else "Нет"
        
        print(f"{name:<12} {height:<8} {nodes:<8} {balanced:<15}")
    
    # Теоретические оценки
    print(f"\nТЕОРЕТИЧЕСКИЕ ОЦЕНКИ:")
    print(f"Количество ключей: {n}")
    print(f"BST (худший случай): O(n) = {n}")
    print(f"AVL (максимум): ≤ 1.44·log₂({n}) ≈ {1.44 * math.log2(n):.2f}")
    print(f"RB (максимум): ≤ 2·log₂({n}) ≈ {2 * math.log2(n):.2f}")

#  ОСНОВНАЯ ПРОГРАММА 

def main():
    """Основная функция программы"""
    print("="*80)
    print("ИССЛЕДОВАНИЕ ВЫСОТ ДЕРЕВЬЕВ ПОИСКА".center(80))
    print("="*80)
    print("Деревья: BST, AVL, Красно-черные")
    print("="*80)
    
    # Проверяем наличие matplotlib
    try:
        import matplotlib
        matplotlib_available = True
    except ImportError:
        matplotlib_available = False
        print("\n⚠ Matplotlib не установлен. Будут показаны только текстовые результаты.")
        print("Для построения графиков установите: python3 -m pip install matplotlib numpy")
    
    # Часть 1: Тестирование деревьев
    random.seed(42)
    print("\nЧАСТЬ 1: ТЕСТИРОВАНИЕ ДЕРЕВЬЕВ")
    print("="*80)
    
    test_tree(BST, "БИНАРНОЕ ДЕРЕВО ПОИСКА (BST)")
    test_tree(AVLTree, "АВЛ-ДЕРЕВО")
    test_tree(RedBlackTree, "КРАСНО-ЧЕРНОЕ ДЕРЕВО")
    
    # Сравнение
    compare_trees()
    
    # Часть 2: Эксперименты (текстовые)
    print("\n\nЧАСТЬ 2: ЭКСПЕРИМЕНТАЛЬНЫЕ ИССЛЕДОВАНИЯ")
    print("="*80)
    run_text_based_experiments()
    
    # Часть 3: Графики (если доступен matplotlib)
    if matplotlib_available:
        print("\n\nЧАСТЬ 3: ВИЗУАЛИЗАЦИЯ РЕЗУЛЬТАТОВ")
        print("="*80)
        print("Построение графиков...")
        plot_experiments_with_matplotlib()
    else:
        print("\n" + "="*80)
        print("ДЛЯ ПОСТРОЕНИЯ ГРАФИКОВ:".center(80))
        print("="*80)
        print("Установите matplotlib командой:")
        print("python3 -m pip install matplotlib numpy")
        print("\nПосле установки перезапустите программу.")
    
    print("\n" + "="*80)
    print("ПРОГРАММА ЗАВЕРШЕНА".center(80))
    print("="*80)

if __name__ == "__main__":
    main()