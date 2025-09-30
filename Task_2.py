import turtle
import math

# --- Параметри для L-System фрактала "Дерево" ---
# Кут відхилення гілки від вертикалі (загальний кут між гілками = 2 * ANGLE = 90 градусів)
ANGLE = 45 
# Коефіцієнт зменшення довжини гілки (k < 1). Вибрано 0.7 для гарного візуального результату.
SCALE_FACTOR = 0.7 

def draw_pythagoras_tree(t, side_length, level):
    """
    Рекурсивно малює фрактал "Дерево" згідно з новим алгоритмом.

    Алгоритм: "Стовбур" (l) розгалужується на дві гілки (k*l) під кутом 90 градусів.
    Кожна гілка відхиляється на 45 градусів від вертикалі.

    Args:
        t (turtle.Turtle): Об'єкт "черепашка" для малювання.
        side_length (float): Довжина поточного сегмента (l).
        level (int): Поточний рівень рекурсії.
    """
    if level == 0:
        return

    # Встановлення кольору та товщини лінії
    t.color("saddlebrown" if level > 4 else "green")
    t.width(max(1, level / 2)) # Товщина лінії зменшується з рівнем

    # 1. Малюємо поточний сегмент ("стовбур")
    t.pendown()
    t.forward(side_length)
    t.penup()
    
    # Зберігаємо напрямок перед розгалуженням
    head_split = t.heading()

    # Довжина наступних гілок
    new_side_length = side_length * SCALE_FACTOR

    # --- 2. Рекурсивний виклик для ЛІВОЇ гілки ---
    
    # 2.1. Поворот на 45 градусів ліворуч від вертикалі
    t.left(ANGLE) 
    
    # 2.2. Рекурсія
    draw_pythagoras_tree(t, new_side_length, level - 1)
    
    # --- 3. Рекурсивний виклик для ПРАВОЇ гілки ---
    
    # 3.1. Відкат до позиції розгалуження та поворот
    # Повертаємось до початкового напрямку (head_split)
    t.setheading(head_split) 
    # Поворот на 45 градусів праворуч від вертикалі
    t.right(ANGLE)           

    # 3.2. Рекурсія
    draw_pythagoras_tree(t, new_side_length, level - 1)

    # --- 4. Фінальний відкат (Повертаємось на вихідну позицію) ---
    t.setheading(head_split) # Повертаємось до напрямку перед розгалуженням
    t.backward(side_length)
    
def setup_tree():
    """Налаштовує графічне вікно та запускає малювання."""
    
    while True:
        try:
            user_level = int(input("Введіть рівень рекурсії для Дерева (рекомендовано 8-12): "))
            if 0 <= user_level <= 15:
                break
            else:
                print("Будь ласка, введіть число від 0 до 15.")
        except ValueError:
            print("Невірний ввід. Будь ласка, введіть ціле число.")

    # Налаштування вікна Turtle
    screen = turtle.Screen()
    screen.setup(width=900, height=900)
    screen.title(f"Фрактал 'Дерево' (L-система) - Рівень {user_level}")
    screen.bgcolor("white")
    
    # Створення об'єкта Turtle
    t = turtle.Turtle()
    t.speed(0) # Максимальна швидкість
    t.hideturtle()
    t.penup()
    
    # Початкова позиція (центр низу екрана)
    start_side = 120 # Довжина стовбура
    t.goto(0, -350) 
    t.setheading(90) # Починаємо малювати, дивлячись вгору (вертикальний відрізок)
    
    print(f"Починаємо малювати Дерево на рівні {user_level}...")
    
    # Запуск рекурсивного малювання
    draw_pythagoras_tree(t, start_side, user_level)
    
    turtle.done()

if __name__ == "__main__":
    setup_tree()
