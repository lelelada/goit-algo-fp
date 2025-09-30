import operator

# Дані про їжу: {страва: {вартість, калорійність}}
ITEMS = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

def greedy_algorithm(items: dict, budget: int) -> dict:
    """
    Реалізує жадібний алгоритм для задачі про рюкзак.
    Вибирає страви, максимізуючи співвідношення калорії/вартість.

    Args:
        items (dict): Словник страв.
        budget (int): Максимальний бюджет.

    Returns:
        dict: Словник обраних страв та загальні показники.
    """
    # 1. Обчислення співвідношення Калорії/Вартість для кожної страви
    # (Це ключовий елемент жадібного алгоритму)
    item_ratios = {}
    for name, data in items.items():
        # Співвідношення = Калорійність / Вартість. Запобігаємо діленню на нуль.
        ratio = data["calories"] / data["cost"] if data["cost"] > 0 else float('inf')
        item_ratios[name] = {
            "ratio": ratio,
            "cost": data["cost"],
            "calories": data["calories"]
        }

    # 2. Сортування страв за спаданням співвідношення
    # Сортуємо за елементом 'ratio'
    sorted_items = sorted(
        item_ratios.items(), 
        key=lambda item: item[1]['ratio'], 
        reverse=True
    )
    
    # 3. Вибір страв
    selected_items = {}
    current_cost = 0
    total_calories = 0

    print(f"--- Жадібний алгоритм (Бюджет: {budget}) ---")
    print("Порядок вибору (за Калорії/Вартість):")
    
    for name, data in sorted_items:
        cost = data['cost']
        calories = data['calories']
        ratio = data['ratio']
        
        # Якщо страва поміщається в бюджет
        if current_cost + cost <= budget:
            current_cost += cost
            total_calories += calories
            selected_items[name] = {"cost": cost, "calories": calories}
            print(f"- Обрано '{name}': Вартість={cost}, Калорії={calories}, Ratio={ratio:.2f}")
        else:
            print(f"- Пропущено '{name}': Не поміщається (Потрібно: {cost}, Залишок: {budget - current_cost})")

    return {
        "selected_items": selected_items,
        "total_cost": current_cost,
        "total_calories": total_calories
    }

def dynamic_programming(items: dict, budget: int) -> dict:
    """
    Реалізує алгоритм динамічного програмування (ДП) для задачі про рюкзак (0/1).
    Знаходить оптимальний набір страв, що максимізує калорійність.
    
    Часова складність: O(N * W), де N - кількість страв, W - бюджет.

    Args:
        items (dict): Словник страв.
        budget (int): Максимальний бюджет.

    Returns:
        dict: Словник обраних страв та загальні показники.
    """
    item_names = list(items.keys())
    # Ваги (вартості) та Значення (калорії)
    costs = [items[name]["cost"] for name in item_names]
    calories = [items[name]["calories"] for name in item_names]
    num_items = len(item_names)
    
    # 1. Створення таблиці ДП: dp[i][j] = максимальна калорійність, 
    # яку можна отримати з перших i страв при бюджеті j
    # Додаємо +1, щоб індекси відповідали кількості страв/бюджету
    dp = [[0] * (budget + 1) for _ in range(num_items + 1)]
    
    # 2. Заповнення таблиці ДП
    for i in range(1, num_items + 1):
        item_cost = costs[i - 1]
        item_calories = calories[i - 1]
        
        for j in range(1, budget + 1):
            if item_cost <= j:
                # Випадок 1: Беремо поточну страву
                # Калорії = (поточні калорії) + (оптимальні калорії для решти бюджету)
                val_with_item = item_calories + dp[i - 1][j - item_cost]
                
                # Випадок 2: Не беремо поточну страву
                val_without_item = dp[i - 1][j]
                
                # Вибираємо максимальне значення
                dp[i][j] = max(val_with_item, val_without_item)
            else:
                # Якщо вартість страви більша за поточний бюджет j, не беремо її
                dp[i][j] = dp[i - 1][j]

    total_calories = dp[num_items][budget]
    
    # 3. Відновлення оптимального набору страв
    selected_items = {}
    current_budget = budget
    
    for i in range(num_items, 0, -1):
        # Якщо значення в dp[i][current_budget] відрізняється від dp[i-1][current_budget],
        # це означає, що ми взяли страву i
        if dp[i][current_budget] != dp[i - 1][current_budget]:
            name = item_names[i - 1]
            cost = costs[i - 1]
            cal = calories[i - 1]
            
            selected_items[name] = {"cost": cost, "calories": cal}
            current_budget -= cost
    
    # 4. Форматування результату
    total_cost = budget - current_budget # Фактично витрачений бюджет
    
    return {
        "selected_items": selected_items,
        "total_cost": total_cost,
        "total_calories": total_calories
    }


# --- ДЕМОНСТРАЦІЙНИЙ КОД ---

# Приклад 1: Обмежений бюджет (випадок, де Жадібний алгоритм працює добре)
MAX_BUDGET_1 = 70
print(f"===========================================================")
print(f"                  ТЕСТ З БЮДЖЕТОМ {MAX_BUDGET_1}")
print(f"===========================================================\n")

# 1. Жадібний алгоритм
greedy_result = greedy_algorithm(ITEMS, MAX_BUDGET_1)
print("\n--- Результат Жадібного алгоритму ---")
print(f"Обрані страви: {list(greedy_result['selected_items'].keys())}")
print(f"Загальна вартість: {greedy_result['total_cost']}")
print(f"Загальна калорійність: {greedy_result['total_calories']}")
print("\n" + "="*50 + "\n")


# 2. Динамічне програмування
dp_result = dynamic_programming(ITEMS, MAX_BUDGET_1)
print("\n--- Результат Динамічного програмування ---")
print(f"Обрані страви: {list(dp_result['selected_items'].keys())}")
print(f"Загальна вартість: {dp_result['total_cost']}")
print(f"Загальна калорійність: {dp_result['total_calories']}")
print("\n" + "="*50 + "\n")
