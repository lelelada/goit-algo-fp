# Клас, що представляє один вузол однозв'язного списку
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Клас, що представляє сам однозв'язний список
class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        """Додає новий вузол в кінець списку."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def display(self, message="Список:"):
        """Виводить вміст списку."""
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        print(f"{message} {elements}")

# --- Завдання 1.1: Реверсування однозв'язного списку ---
def reverse_list(llist):
    """
    Реверсує однозв'язний список, змінюючи посилання між вузлами.
    Часова складність: O(n)
    """
    prev = None
    current = llist.head
    
    while current is not None:
        # Зберігаємо наступний вузол
        next_node = current.next
        
        # Змінюємо посилання: наступний вузол стає попереднім
        current.next = prev
        
        # Пересуваємо покажчики на один крок вперед
        prev = current
        current = next_node
    
    # Голова списку тепер вказує на останній елемент, який став першим (prev)
    llist.head = prev
    return llist

# --- Завдання 1.2: Алгоритм сортування злиттям (Merge Sort) ---

def sort_list(llist):
    """
    Сортує однозв'язний список за допомогою сортування злиттям.
    Складність: O(n log n)
    """
    llist.head = merge_sort_recursive(llist.head)
    return llist

def merge_sort_recursive(head):
    """Рекурсивна функція сортування злиттям."""
    # Базовий випадок: якщо список порожній або має один елемент
    if head is None or head.next is None:
        return head
    
    # 1. Розділення списку на дві половини
    middle = get_middle(head)
    next_to_middle = middle.next
    middle.next = None  # Розриваємо список на дві частини
    
    # 2. Рекурсивне сортування обох половин
    left = merge_sort_recursive(head)
    right = merge_sort_recursive(next_to_middle)
    
    # 3. Злиття відсортованих половин
    sorted_list = sorted_merge(left, right)
    return sorted_list

def get_middle(head):
    """Знаходить середній вузол списку за допомогою методу двох покажчиків (Turtle and Hare)."""
    if head is None:
        return head
    
    slow = head
    fast = head
    
    # fast рухається вдвічі швидше за slow, коли fast досягне кінця, slow буде посередині
    while fast.next is not None and fast.next.next is not None:
        slow = slow.next
        fast = fast.next.next
        
    return slow

# --- Завдання 1.3: Об'єднання двох відсортованих списків ---
def sorted_merge(head1, head2):
    """
    Об'єднує два відсортовані однозв'язні списки (head1 і head2) в один відсортований список.
    Використовується в алгоритмі сортування злиттям, але може викликатися окремо.
    Часова складність: O(n + m), де n і m — довжини списків.
    """
    # Створюємо фіктивний вузол для початку об'єднаного списку
    temp = Node(0)
    current = temp
    
    # Поки обидва списки мають елементи
    while head1 is not None and head2 is not None:
        if head1.data <= head2.data:
            current.next = head1
            head1 = head1.next
        else:
            current.next = head2
            head2 = head2.next
        current = current.next
        
    # Додаємо залишки, якщо один зі списків довший за інший
    if head1 is not None:
        current.next = head1
    elif head2 is not None:
        current.next = head2
        
    # Повертаємо голову нового відсортованого списку (перший елемент після temp)
    return temp.next

# --- Демонстрація роботи ---
if __name__ == "__main__":
    
    # Ініціалізація списку для реверсування та сортування
    llist1 = LinkedList()
    llist1.append(10)
    llist1.append(2)
    llist1.append(50)
    llist1.append(5)
    llist1.append(1)
    llist1.append(40)
    
    llist1.display("Початковий список")
    
    # 1. Реверсування списку
    reverse_list(llist1)
    llist1.display("Після реверсування")
    
    # 2. Сортування списку (використовуючи Merge Sort)
    sort_list(llist1)
    llist1.display("Після сортування")
    
    # 3. Об'єднання двох відсортованих списків
    
    # Створення другого відсортованого списку
    llist_a = LinkedList()
    llist_a.append(3)
    llist_a.append(15)
    llist_a.append(25)
    llist_a.append(55)
    llist_a.display("\nСписок A (відсортований)")
    
    # Об'єднання llist1 (відсортованого) та llist_a
    
    # Створюємо новий список для результату об'єднання
    llist_merged = LinkedList()
    
    # Функція sorted_merge повертає голову нового списку, 
    # а не об'єднаний об'єкт LinkedList
    new_head = sorted_merge(llist1.head, llist_a.head)
    llist_merged.head = new_head
    
    llist_merged.display("Після об'єднання (llist1 + llist_a)")
