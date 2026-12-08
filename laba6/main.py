import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = "variant_01.csv"
CHART_FILE = "variant_01_top5_revenue.png"


# ==========================================
# Частина 1: Генерація даних та збереження (NumPy + Pandas)
# ==========================================
def part_1_generate_data():
    print("\n--- Частина 1: Генерація даних (NumPy) та збереження у CSV ---")
    rng = np.random.default_rng(seed=42)
    n = 200

    # 1. 200 дат, починаючи з '2023-01-01' (випадкові дати в межах 2023 року або послідовні)
    # Використаємо випадкові дні в межах 120 днів від 2023-01-01, щоб на одну дату припадало кілька чеків
    start_date = np.datetime64("2023-01-01")
    random_days = rng.integers(0, 120, size=n)
    dates = start_date + random_days.astype("timedelta64[D]")

    # 2. 200 product_id (цілі числа від 1001 до 1010 включно)
    product_ids = rng.integers(1001, 1011, size=n)

    # 3. 200 quantity (цілі числа від 1 до 5 включно)
    quantities = rng.integers(1, 6, size=n)

    # 4. 200 price (числа з комою від 50.00 до 1000.00)
    prices = np.round(rng.uniform(50.00, 1000.00, size=n), 2)

    # Створення DataFrame та збереження у variant_01.csv
    df = pd.DataFrame({
        "date": dates,
        "product_id": product_ids,
        "quantity": quantities,
        "price": prices,
    })
    df.sort_values("date", inplace=True)
    df.to_csv(CSV_FILE, index=False)

    print(f"Згенеровано {len(df)} записів і збережено у файл '{CSV_FILE}'.")
    print("Перші 5 рядків згенерованих даних:")
    print(df.head().to_string(index=False))


# ==========================================
# Частина 2: Читання даних та аналіз (Pandas)
# ==========================================
def part_2_analyze_data():
    print("\n--- Частина 2: Аналіз продажів (Pandas) ---")
    try:
        df = pd.read_csv(CSV_FILE)
    except FileNotFoundError:
        print(f"Файл '{CSV_FILE}' не знайдено! Спочатку виконайте Частину 1.")
        return None

    df["date"] = pd.to_datetime(df["date"])

    # 1. Стовпець total_revenue (quantity * price)
    df["total_revenue"] = (df["quantity"] * df["price"]).round(2)

    # 2. Топ-3 найприбутковіші product_id за total_revenue
    product_revenue = (
        df.groupby("product_id")["total_revenue"]
        .sum()
        .sort_values(ascending=False)
    )
    print("\n1) Топ-3 найприбутковіші product_id за total_revenue:")
    for pid, rev in product_revenue.head(3).items():
        print(f"   Product ID {pid}: {rev:,.2f} грн")

    # 3. Загальна виручка та середня кількість товарів у чеку для кожного місяця
    df["month"] = df["date"].dt.to_period("M")
    monthly_stats = df.groupby("month").agg(
        total_revenue=("total_revenue", "sum"),
        avg_quantity_per_order=("quantity", "mean"),
    ).round(2)
    print("\n2) Загальна виручка та середня кількість товарів у чеку по місяцях:")
    print(monthly_stats.to_string())

    # 4. Додатково (*): 7-денне ковзне середнє для денної виручки та аномальні дні (+50%)
    daily_revenue = (
        df.groupby("date")["total_revenue"]
        .sum()
        .reset_index()
        .sort_values("date")
    )
    daily_revenue["rolling_7d_avg"] = (
        daily_revenue["total_revenue"].rolling(window=7, min_periods=1).mean().round(2)
    )
    spike_days = daily_revenue[
        daily_revenue["total_revenue"] > 1.5 * daily_revenue["rolling_7d_avg"]
    ]

    print("\n3) Дні, коли денна виручка була на >50% вищою за 7-денне ковзне середнє:")
    if spike_days.empty:
        print("   Таких днів не виявлено.")
    else:
        print(spike_days.to_string(index=False))

    return product_revenue


# ==========================================
# Частина 3: Візуалізація результатів (Matplotlib)
# ==========================================
def part_3_visualize_data():
    print("\n--- Частина 3: Побудова графіка (Matplotlib) ---")
    try:
        df = pd.read_csv(CSV_FILE)
    except FileNotFoundError:
        print(f"Файл '{CSV_FILE}' не знайдено! Спочатку виконайте Частину 1.")
        return

    df["total_revenue"] = df["quantity"] * df["price"]
    top5_products = (
        df.groupby("product_id")["total_revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    plt.figure(figsize=(9, 5))
    bars = plt.bar(
        top5_products.index.astype(str),
        top5_products.values,
        color=["#1f77b4", "#2ca02c", "#ff7f0e", "#9467bd", "#17becf"],
        edgecolor="black",
        width=0.55,
    )

    plt.title("Топ-5 товарів (product_id) за загальною виручкою", fontsize=14, fontweight="bold")
    plt.xlabel("ID товару (product_id)", fontsize=12)
    plt.ylabel("Загальна виручка (total_revenue)", fontsize=12)
    plt.grid(axis="y", linestyle="--", alpha=0.6)

    # Підписи значень над стовпцями
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height + max(top5_products.values) * 0.015,
            f"{height:,.2f}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
        )

    plt.ylim(0, max(top5_products.values) * 1.12)
    plt.tight_layout()
    plt.savefig(CHART_FILE, dpi=150)
    print(f"Графік збережено у файл '{CHART_FILE}'.")
    plt.show()


# ==========================================
# Головне меню
# ==========================================
def main():
    while True:
        print("\n==============================================")
        print("  МЕНЮ ЛАБОРАТОРНОЇ РОБОТИ №6 (Варіант 1)")
        print("==============================================")
        print("1. Частина 1 — Генерація даних у variant_01.csv (NumPy)")
        print("2. Частина 2 — Аналіз продажів з CSV (Pandas)")
        print("3. Частина 3 — Візуалізація топ-5 товарів (Matplotlib)")
        print("4. Виконати всі частини послідовно (1 -> 2 -> 3)")
        print("0. Вихід")
        print("==============================================")

        choice = input("Оберіть пункт меню (0-4): ").strip()

        if choice == "1":
            part_1_generate_data()
        elif choice == "2":
            part_2_analyze_data()
        elif choice == "3":
            part_3_visualize_data()
        elif choice == "4":
            part_1_generate_data()
            part_2_analyze_data()
            part_3_visualize_data()
        elif choice == "0":
            print("Роботу завершено.")
            break
        else:
            print("Некоректний вибір. Введіть число від 0 до 4.")


if __name__ == "__main__":
    main()