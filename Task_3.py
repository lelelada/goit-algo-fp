import heapq
from collections import defaultdict
import networkx as nx
import matplotlib.pyplot as plt

class Graph:
    """
    Клас для представлення зваженого орієнтованого графа.
    Використовує словник для зберігання списків суміжності.
    """
    def __init__(self):
        # adj[u] = [(v, weight), ...] означає, що є ребро з u до v з вагою weight
        self.adj = defaultdict(list)
        self.nodes = set()

    def add_edge(self, u, v, weight):
        """
        Додає ребро (u, v) з вагою weight до графа.
        """
        self.adj[u].append((v, weight))
        self.nodes.add(u)
        self.nodes.add(v)

def dijkstra(graph, start_node):
    """
    Реалізація алгоритму Дейкстри для знаходження найкоротших шляхів
    у зваженому графі з використанням бінарної мінімальної купи (heapq).

    Часова складність: O((V + E) log V).

    Args:
        graph (Graph): Об'єкт графа.
        start_node: Початкова вершина.

    Returns:
        tuple: (distances, predecessors), де distances - словник відстаней,
               а predecessors - словник попередників для відновлення шляху.
    """
    
    # 1. Ініціалізація
    # Словник для зберігання найкоротших відстаней від start_node до всіх інших вершин
    distances = {node: float('inf') for node in graph.nodes}
    distances[start_node] = 0
    
    # Словник для зберігання попередників для відновлення шляху
    predecessors = {node: None for node in graph.nodes}
    
    # Мінімальна купа для ефективного вибору вершини з найменшою поточною відстанню.
    min_heap = [(0, start_node)]
    
    # 2. Основний цикл алгоритму
    while min_heap:
        current_distance, current_node = heapq.heappop(min_heap)
        
        if current_distance > distances[current_node]:
            continue
            
        # Обробляємо сусідні вершини
        for neighbor, weight in graph.adj[current_node]:
            distance = current_distance + weight
            
            # Релаксація: якщо знайдено коротший шлях до сусіда
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                predecessors[neighbor] = current_node
                
                # Додаємо елемент у мінімальну купу
                heapq.heappush(min_heap, (distance, neighbor))
                
    return distances, predecessors

def reconstruct_path(predecessors, end_node, start_node):
    """
    Відновлює найкоротший шлях від start_node до end_node.
    """
    path = []
    current = end_node
    # Йдемо від кінцевої вершини до початкової за допомогою predecessors
    while current is not None:
        path.append(current)
        if current == start_node:
            break
        current = predecessors.get(current)
    
    path.reverse()
    
    if path and path[0] == start_node:
        return path
    else:
        return []

def visualize_graph(graph, distances, start_node, end_node, shortest_path):
    """
    Візуалізує граф і підсвічує найкоротший шлях.
    
    Args:
        graph (Graph): Об'єкт графа.
        distances (dict): Словник найкоротших відстаней.
        start_node: Початкова вершина.
        end_node: Кінцева вершина.
        shortest_path (list): Список вершин найкоротшого шляху.
    """
    G = nx.DiGraph()
    edge_labels = {}
    
    # Додавання ребер та ваг до networkx графа
    for u in graph.adj:
        for v, weight in graph.adj[u]:
            G.add_edge(u, v, weight=weight)
            edge_labels[(u, v)] = weight

    # Визначення позицій для вершин (для орієнтованого графа краще 'shell' або 'spring')
    pos = nx.spring_layout(G, seed=42)
    
    # Кольори для вершин
    node_colors = ['#FFC300' if node == start_node else 
                   '#C70039' if node == end_node else 
                   '#336699' for node in G.nodes()]
    
    # Створення словника міток для вершин (з відстанню)
    node_labels = {node: f"{node}\n({distances[node] if distances[node] != float('inf') else 'inf'})" for node in G.nodes()}

    # Кольори та стиль для ребер найкоротшого шляху
    path_edges = list(zip(shortest_path, shortest_path[1:]))
    edge_colors = ['#FF5733' if edge in path_edges else 'gray' for edge in G.edges()]
    edge_widths = [3 if edge in path_edges else 1 for edge in G.edges()]

    plt.figure(figsize=(12, 8))
    
    # Малювання вершин
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=1500, alpha=0.9)
    
    # Малювання ребер
    nx.draw_networkx_edges(G, pos, edgelist=G.edges(), edge_color=edge_colors, width=edge_widths, arrowsize=20)
    
    # Малювання міток вершин
    nx.draw_networkx_labels(G, pos, labels=node_labels, font_size=10, font_color='black', font_weight='bold')
    
    # Малювання міток ребер (ваги)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='darkblue', font_size=10)
    
    plt.title(f"Алгоритм Дейкстри: Найкоротший шлях від {start_node} до {end_node}")
    plt.axis('off')
    plt.show()


# --- Демонстрація роботи ---
if __name__ == "__main__":
    
    # Створення графа
    g = Graph()
    
    # Додавання ребер: (джерело, призначення, вага)
    g.add_edge('A', 'B', 4)
    g.add_edge('A', 'C', 2)
    g.add_edge('B', 'E', 3)
    g.add_edge('C', 'B', 1)
    g.add_edge('C', 'D', 6)
    g.add_edge('D', 'E', 1)
    g.add_edge('D', 'F', 2)
    g.add_edge('E', 'F', 5)
    g.add_edge('F', 'G', 3)
    
    start_node = 'A'
    end_node = 'G'
    
    print(f"Запуск алгоритму Дейкстри від початкової вершини: {start_node}\n")
    
    # Обчислення найкоротших шляхів
    distances, predecessors = dijkstra(g, start_node)
    
    print("--- Результати найкоротших відстаней ---")
    
    # Виведення результатів
    for node in sorted(distances):
        distance = distances[node]
        if distance == float('inf'):
            print(f"Відстань до {node}: Нескінченність (недосяжна)")
        else:
            print(f"Відстань до {node}: {distance}")

    print("\n--- Відновлення найкоротшого шляху ---")
    shortest_path = reconstruct_path(predecessors, end_node, start_node)
    
    if shortest_path:
        final_distance = distances[end_node]
        shortest_path_str = " -> ".join(map(str, shortest_path))
        print(f"Найкоротший шлях до {end_node} (вага {final_distance}):")
        print(f"   {shortest_path_str}")
        
        # --- Візуалізація графа ---
        visualize_graph(g, distances, start_node, end_node, shortest_path)
    else:
        print(f"Вершина {end_node} недосяжна.")
