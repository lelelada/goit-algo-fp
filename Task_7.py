import random
import matplotlib.pyplot as plt
import collections
import numpy as np

# ====================================================================
# 1. Функція імітації (Метод Монте-Карло)
# ====================================================================

def monte_carlo_dice_simulation(num_rolls: int) -> collections.Counter:
    """
    Імітує кидки двох кубиків N разів і підраховує частоту кожної суми.

    Args:
        num_rolls (int): Кількість імітованих кидків.

    Returns:
        collections.Counter: Словник, де ключ - сума (2-12), значення - кількість випадань.
    """
    # Counter - спеціалізований словник для підрахунку хешованих об'єктів
    sum_counts = collections.Counter()
    
    # Моделювання кидків
    for _ in range(num_rolls):
        # Кидок першого кубика (число від 1 до 6 включно)
        dice1 = random.randint(1, 6)
        # Кидок другого кубика
        dice2 = random.randint(1, 6)
        
        current_sum = dice1 + dice2
        sum_counts[current_sum] += 1
        
    return sum_counts

# ====================================================================
# 2. Аналітичні (Теоретичні) Ймовірності
# ====================================================================

def get_theoretical_probabilities() -> dict:
    """
    Повертає теоретичні ймовірності сум при киданні двох чесних кубиків.
    Загальна кількість результатів: 6 * 6 = 36.
    """
    # Кількість способів отримати кожну суму:
    # Сума (Кількість способів)
    # 2 (1), 3 (2), 4 (3), 5 (4), 6 (5), 7 (6), 8 (5), 9 (4), 10 (3), 11 (2), 12 (1)
    ways_to_get_sum = {
        2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6, 8: 5, 9: 4, 10: 3, 11: 2, 12: 1
    }
    TOTAL_OUTCOMES = 36
    
    theoretical_probs = {}
    for sum_val, ways in ways_to_get_sum.items():
        theoretical_probs[sum_val] = ways / TOTAL_OUTCOMES
        
    return theoretical_probs

# ====================================================================
# 3. Виведення та Візуалізація Результатів
# ====================================================================

def display_results(simulation_counts: collections.Counter, num_rolls: int, theoretical_probs: dict):
    """
    Обчислює емпіричні ймовірності, виводить порівняльну таблицю та будує графік.
    """
    
    # Обчислення емпіричних ймовірностей
    empirical_probs = {}
    for sum_val in range(2, 13):
        count = simulation_counts.get(sum_val, 0)
        empirical_probs[sum_val] = count / num_rolls
        
    # Створення таблиці для порівняння
    print("=" * 70)
    print(f"ІМІТАЦІЯ МЕТОДОМ МОНТЕ-КАРЛО ({num_rolls:,} кидків)".replace(",", " "))
    print("=" * 70)
    print(f"{'Сума':<5} | {'Теор. Ймовірність':<20} | {'Емпір. Ймовірність':<20} | {'Відхилення':<10}")
    print("-" * 70)
    
    sums = list(range(2, 13))
    
    for sum_val in sums:
        # Аналітичне значення
        p_theor = theoretical_probs.get(sum_val, 0)
        # Значення Монте-Карло
        p_empir = empirical_probs.get(sum_val, 0)
        
        # Обчислення відхилення
        deviation = abs(p_empir - p_theor)
        
        print(f"{sum_val:<5} | {p_theor*100:<18.2f}% | {p_empir*100:<18.2f}% | {deviation*100:<8.2f}%")
    
    print("=" * 70)
    
    # Візуалізація результатів
    
    # Підготовка даних для графіка
    x_sums = sums
    y_theor = [theoretical_probs[s] for s in sums]
    y_empir = [empirical_probs[s] for s in sums]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Ширина стовпців
    bar_width = 0.35
    
    # Аналітичні (теоретичні) дані
    ax.bar(np.array(x_sums) - bar_width/2, y_theor, bar_width, label='Теоретична Ймовірність', color='darkblue')
    
    # Емпіричні (Монте-Карло) дані
    ax.bar(np.array(x_sums) + bar_width/2, y_empir, bar_width, label=f'Монте-Карло ({num_rolls:,})', color='skyblue')
    
    # Налаштування графіка
    ax.set_xlabel('Сума чисел на двох кубиках')
    ax.set_ylabel('Ймовірність')
    ax.set_title(f'Порівняння Теоретичних та Емпіричних Ймовірностей Сум (N={num_rolls:,})'.replace(",", " "))
    ax.set_xticks(x_sums)
    ax.legend()
    ax.grid(axis='y', linestyle='--')
    
    plt.show()

# ====================================================================
# 4. Виконання симуляції
# ====================================================================

# Кількість кидків (Чим більше, тим точніший результат)
NUMBER_OF_ROLLS = 1_000_000 

# Отримання теоретичних ймовірностей
THEORETICAL_PROBABILITIES = get_theoretical_probabilities()

# Проведення імітації методом Монте-Карло
simulation_counts = monte_carlo_dice_simulation(NUMBER_OF_ROLLS)

# Відображення результатів
display_results(simulation_counts, NUMBER_OF_ROLLS, THEORETICAL_PROBABILITIES)
