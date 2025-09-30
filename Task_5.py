import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# ====================================================================
# 1. Клас Вузла (Node)
# ====================================================================

class Node:
    """
    Представлення вузла бінарного дерева.
    """
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color  # Колір вузла
        self.id = str(uuid.uuid4())  # Унікальний ідентифікатор

# ====================================================================
# 2. Функції побудови та малювання графа
# ====================================================================

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """
    Рекурсивно додає вузли та ребра до графа NetworkX і визначає їхні позиції.
    (Логіка з Завдання 4)
    """
    if node is not None:
        # Зберігаємо унікальний id та значення
        graph.add_node(node.id, color=node.color, label=node.val)
        
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
            
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
            
    return graph


def draw_tree(tree_root, title, node_colors_map=None):
    """
    Малює бінарне дерево, використовуючи задану карту кольорів.
    """
    if tree_root is None:
        print("Дерево порожнє.")
        return

    tree = nx.DiGraph()
    # Початкова позиція кореня (0, 0)
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    # Застосування кольорів обходу або стандартного кольору
    colors = []
    if node_colors_map:
        colors = [node_colors_map.get(node[0], 'gray') for node in tree.nodes(data=True)]
    else:
        colors = [node[1]['color'] for node in tree.nodes(data=True)]
        
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 7))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, 
            node_size=3000, node_color=colors, font_size=12, 
            node_shape='o', edge_color='gray', linewidths=2)
    
    plt.title(title, fontsize=16)
    plt.show()

# ====================================================================
# 3. Генератор кольорів (темний -> світлий)
# ====================================================================

def generate_colors(n, start_rgb=(50, 50, 150), end_rgb=(200, 200, 250)):
    """
    Генерує послідовність n кольорів, інтерполюючи від темного (start_rgb) 
    до світлого (end_rgb). Повертає список HEX-кодів.
    """
    colors = []
    if n == 0:
        return colors
    
    for i in range(n):
        # Коефіцієнт інтерполяції
        t = i / (n - 1) if n > 1 else 0
        
        # Лінійна інтерполяція для кожного каналу R, G, B
        r = int(start_rgb[0] + (end_rgb[0] - start_rgb[0]) * t)
        g = int(start_rgb[1] + (end_rgb[1] - start_rgb[1]) * t)
        b = int(start_rgb[2] + (end_rgb[2] - start_rgb[2]) * t)
        
        # Перетворення RGB на HEX-код
        colors.append(f'#{r:02x}{g:02x}{b:02x}')
        
    return colors

# ====================================================================
# 4. Обхід у глибину (DFS) - Ітеративний з використанням Стеку
# ====================================================================

def traverse_dfs_and_colorize(root: Node, total_nodes: int) -> dict:
    """
    Виконує обхід дерева в глибину (Pre-order) і повертає карту кольорів.
    Використовує СТЕК.
    """
    if not root:
        return {}

    # Стек для DFS
    stack = [root]
    
    # Послідовність кольорів від темного до світлого
    color_sequence = generate_colors(total_nodes)
    
    # Карта id вузла -> колір
    color_map = {}
    color_index = 0
    
    # Послідовність відвідування вузлів (для перевірки)
    traversal_order = [] 

    while stack:
        current_node = stack.pop()
        
        # Обробка (відвідування) вузла
        traversal_order.append(current_node.val)
        color_map[current_node.id] = color_sequence[color_index]
        color_index += 1
        
        # Додаємо правого нащадка першим, щоб він був оброблений останнім
        if current_node.right:
            stack.append(current_node.right)
            
        # Додаємо лівого нащадка другим
        if current_node.left:
            stack.append(current_node.left)
            
    print(f"Порядок обходу (DFS): {traversal_order}")
    return color_map

# ====================================================================
# 5. Обхід у ширину (BFS) - Ітеративний з використанням Черги
# ====================================================================

def traverse_bfs_and_colorize(root: Node, total_nodes: int) -> dict:
    """
    Виконує обхід дерева в ширину (Level-order) і повертає карту кольорів.
    Використовує ЧЕРГУ (deque).
    """
    if not root:
        return {}

    # Черга для BFS
    queue = deque([root])
    
    # Послідовність кольорів від темного до світлого
    color_sequence = generate_colors(total_nodes)
    
    # Карта id вузла -> колір
    color_map = {}
    color_index = 0
    
    # Послідовність відвідування вузлів
    traversal_order = [] 

    while queue:
        current_node = queue.popleft() # Вилучаємо елемент з початку черги
        
        # Обробка (відвідування) вузла
        traversal_order.append(current_node.val)
        color_map[current_node.id] = color_sequence[color_index]
        color_index += 1

        # Додаємо лівого нащадка (якщо є)
        if current_node.left:
            queue.append(current_node.left)
            
        # Додаємо правого нащадка (якщо є)
        if current_node.right:
            queue.append(current_node.right)
            
    print(f"Порядок обходу (BFS): {traversal_order}")
    return color_map

# ====================================================================
# 6. Основна Демонстрація
# ====================================================================

# Створення дерева (приклад з Завдання 4)
root = Node(0)
root.left = Node(4)
root.left.left = Node(5)
root.left.right = Node(10)
root.right = Node(1)
root.right.left = Node(3)

# Обчислення загальної кількості вузлів для генерації кольорів
def count_nodes(node):
    if not node: return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)

TOTAL_NODES = count_nodes(root)

print("------------------------------------------------------------------")
print(f"Загальна кількість вузлів у дереві: {TOTAL_NODES}")
print("------------------------------------------------------------------\n")

# --- Обхід 1: Обхід у Глибину (DFS) ---
dfs_colors = traverse_dfs_and_colorize(root, TOTAL_NODES)
draw_tree(root, "Візуалізація Обходу в Глибину (DFS) | Темний -> Світлий", dfs_colors)


# --- Обхід 2: Обхід у Ширину (BFS) ---
bfs_colors = traverse_bfs_and_colorize(root, TOTAL_NODES)
draw_tree(root, "Візуалізація Обходу в Ширину (BFS) | Темний -> Світлий", bfs_colors)
