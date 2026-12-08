from functools import reduce


# ==========================================
# Завдання 3: Узагальнена функція сортування
# ==========================================
def create_sorter(sort_keys):
    """
    Приймає список кортежів (ключ, напрямок), де напрямок — 'asc' або 'desc',
    і повертає ключ-функцію для sorted(..., key=...).
    """
    def sort_key(item):
        key_tuple = []
        for field, direction in sort_keys:
            val = item[field]
            if direction == 'desc':
                if isinstance(val, (int, float)):
                    key_tuple.append(-val)
                else:
                    # Для рядків при 'desc' використовуємо інверсію кодів символів
                    key_tuple.append([-ord(ch) for ch in str(val)])
            else:
                key_tuple.append(val)
        return tuple(key_tuple)

    return sort_key


def run_task_3():
    print("\n--- Завдання 3: Узагальнена функція сортування ---")
    players = [
        {'name': 'Bob', 'score': 90, 'games_played': 120},
        {'name': 'Alice', 'score': 90, 'games_played': 100},
        {'name': 'Charlie', 'score': 110, 'games_played': 80},
        {'name': 'Diana', 'score': 90, 'games_played': 100},
    ]
    print("Початковий список гравців:")
    for p in players:
        print(" ", p)

    # Сортування за спаданням score, далі за зростанням games_played, далі за name
    complex_sorter = create_sorter([
        ('score', 'desc'),
        ('games_played', 'asc'),
        ('name', 'asc'),
    ])
    sorted_players = sorted(players, key=complex_sorter)

    print("\nВідсортований список (score DESC, games_played ASC, name ASC):")
    for p in sorted_players:
        print(" ", p)


# ==========================================
# Завдання 4: Функція композиції compose
# ==========================================
def compose(*funcs):
    """
    Повертає композицію переданих функцій: результат попередньої
    функції передається як аргумент наступній зліва направо.
    """
    if not funcs:
        return lambda x: x
    return lambda x: reduce(lambda acc, func: func(acc), funcs, x)


def to_upper(s):
    return s.upper()


def add_emphasis(s):
    return f"!!! {s} !!!"


def remove_spaces(s):
    return s.replace(' ', '')


def run_task_4():
    print("\n--- Завдання 4: Функція композиції compose ---")
    process_text = compose(remove_spaces, to_upper, add_emphasis)

    default_text = "hello functional world"
    user_text = input(f"Введіть текст (або натисніть Enter для '{default_text}'): ").strip()
    text_to_process = user_text if user_text else default_text

    result = process_text(text_to_process)
    print(f"Вхідний рядок:  {text_to_process!r}")
    print(f"Результат:       {result!r}")


# ==========================================
# Головне меню
# ==========================================
def main():
    while True:
        print("\n==========================================")
        print("      МЕНЮ ЛАБОРАТОРНОЇ РОБОТИ №4")
        print("==========================================")
        print("3. Завдання 3 — Узагальнена функція сортування")
        print("4. Завдання 4 — Функція композиції compose")
        print("0. Вихід")
        print("==========================================")

        choice = input("Оберіть пункт меню (3, 4 або 0): ").strip()

        if choice == '3':
            run_task_3()
        elif choice == '4':
            run_task_4()
        elif choice == '0':
            print("Роботу завершено.")
            break
        else:
            print("Некоректний вибір. Спробуйте ще раз.")


if __name__ == "__main__":
    main()