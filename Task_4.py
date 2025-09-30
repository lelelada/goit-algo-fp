import uuid
import networkx as nx
import matplotlib.pyplot as plt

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
# 2. Функція перетворення Купи (Масиву) на Зв'язане Дерево
# ====================================================================

def heap_to_tree(heap_array, index=0):
    """
    Перетворює бінарну купу (представлену масивом) на бінарне дерево.
    
    Оскільки бінарна купа зберігається в масиві, де:
    - Лівий нащадок елемента за індексом 'i' знаходиться за індексом '2*i + 1'
    - Правий нащадок елемента за індексом 'i' знаходиться за індексом '2*i + 2'

    Args:
        heap_array (list): Список елементів купи.
        index (int): Поточний індекс у масиві (починаємо з кореня, index=0).

    Returns:
        Node: Корінь сформованого бінарного дерева, або None, якщо індекс поза межами масиву.
    """
    if index < len(heap_array):
        # Створюємо новий вузол
        node = Node(heap_array[index])
        
        # Рекурсивно створюємо лівого нащадка
        node.left = heap_to_tree(heap_array, 2 * index + 1)
        
        # Рекурсивно створюємо правого нащадка
        node.right = heap_to_tree(heap_array, 2 * index + 2)
        
        return node
    return None

# ====================================================================
# 3. Функції візуалізації (з коду, наданого користувачем)
# ====================================================================

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """
    Рекурсивно додає вузли та ребра до графа NetworkX і визначає їхні позиції.
    Використовує ієрархічний підхід для гарного розташування.
    """
    if node is not None:
        # Додавання вузла з його унікальним id та значенням (label)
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


def draw_tree(tree_root):
    """
    Малює бінарне дерево за допомогою NetworkX та Matplotlib.
    """
    if tree_root is None:
        print("Дерево порожнє.")
        return

    tree = nx.DiGraph()
    # Початкова позиція кореня (0, 0)
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    # Збір кольорів та міток для візуалізації
    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 7))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, 
            node_size=3000, node_color=colors, font_size=12, 
            node_shape='o', edge_color='gray', linewidths=2)
    plt.title("Візуалізація Бінарної Купи", fontsize=16)
    plt.show()

# ====================================================================
# 4. Демонстрація
# ====================================================================

# Приклад бінарної мінімальної купи (min-heap) у вигляді масиву
# Властивість min-heap: кожен батьківський елемент менший або дорівнює своїм нащадкам.
HEAP_ARRAY = [1, 5, 10, 6, 8, 12, 15, 7]

# 1. Перетворення купи на структуру дерева
root_node = heap_to_tree(HEAP_ARRAY)

print(f"Початкова купа (масив): {HEAP_ARRAY}")

# 2. Відображення дерева
draw_tree(root_node)

# --- Приклад 2: Максимальна купа ---
# MAX_HEAP_ARRAY = [20, 15, 18, 10, 14, 16, 17]
# root_node_max = heap_to_tree(MAX_HEAP_ARRAY)
# print(f"Початкова купа (масив): {MAX_HEAP_ARRAY}")
# draw_tree(root_node_max)
