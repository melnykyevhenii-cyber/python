def comparable_by(*attrs):
    """
    Декоратор класу, який автоматично генерує методи порівняння
    (__eq__, __lt__, __le__, __gt__, __ge__) за вказаними атрибутами.
    """
    def decorator(cls):
        def _get_key(self):
            return tuple(getattr(self, attr) for attr in attrs)

        def __eq__(self, other):
            if not isinstance(other, self.__class__):
                return NotImplemented
            return _get_key(self) == _get_key(other)

        def __lt__(self, other):
            if not isinstance(other, self.__class__):
                return NotImplemented
            return _get_key(self) < _get_key(other)

        def __le__(self, other):
            if not isinstance(other, self.__class__):
                return NotImplemented
            return _get_key(self) <= _get_key(other)

        def __gt__(self, other):
            if not isinstance(other, self.__class__):
                return NotImplemented
            return _get_key(self) > _get_key(other)

        def __ge__(self, other):
            if not isinstance(other, self.__class__):
                return NotImplemented
            return _get_key(self) >= _get_key(other)

        cls.__eq__ = __eq__
        cls.__lt__ = __lt__
        cls.__le__ = __le__
        cls.__gt__ = __gt__
        cls.__ge__ = __ge__
        return cls

    return decorator


@comparable_by('year', 'speed')
class Car:
    def __init__(self, make: str, model: str, year: int, speed: float = 0.0):
        self.make = make
        self.model = model
        self.year = year
        self.speed = max(0.0, float(speed))

    def accelerate(self, increment: float = 10.0):
        if increment <= 0:
            raise ValueError("Прискорення має бути додатним числом.")
        self.speed += increment
        return self.speed

    def brake(self, decrement: float = 10.0):
        if decrement <= 0:
            raise ValueError("Гальмування має бути додатним числом.")
        self.speed = max(0.0, self.speed - decrement)
        return self.speed

    def __str__(self):
        return f"{self.make} {self.model} ({self.year}) — швидкість: {self.speed} км/год"


class ElectricCar(Car):
    def __init__(self, make: str, model: str, year: int, speed: float = 0.0, battery_level: float = 100.0):
        super().__init__(make, model, year, speed)
        self._battery_level = 0.0
        self.battery_level = battery_level  # Валідація через сеттер

    @property
    def battery_level(self) -> float:
        return self._battery_level

    @battery_level.setter
    def battery_level(self, value: float):
        if not (0 <= value <= 100):
            raise ValueError("Рівень заряду батареї має бути в межах від 0 до 100%.")
        self._battery_level = float(value)

    def accelerate(self, increment: float = 10.0):
        if increment <= 0:
            raise ValueError("Прискорення має бути додатним числом.")
        if self.battery_level <= 0:
            print(f"[{self.make} {self.model}] Батарея розряджена (0%)! Розгін неможливий.")
            return self.speed

        # Витрата заряду: 0.5% за кожні 10 км/год прискорення
        battery_cost = increment * 0.05
        if self.battery_level < battery_cost:
            # Розганяємось пропорційно залишку заряду
            actual_increment = self.battery_level / 0.05
            self.battery_level = 0.0
            super().accelerate(actual_increment)
        else:
            self.battery_level = round(self.battery_level - battery_cost, 2)
            super().accelerate(increment)

        return self.speed

    def __str__(self):
        return (
            f"{self.make} {self.model} ({self.year}) — швидкість: {self.speed} км/год, "
            f"батарея: {self.battery_level}%"
        )


# ==========================================
# Функції меню для демонстрації
# ==========================================
def demo_car():
    print("\n--- 1. Демонстрація класу Car ---")
    car = Car("Toyota", "Camry", 2022, 40)
    print("Створено:", car)
    car.accelerate(25)
    print("Після прискорення (+25):", car)
    car.brake(50)
    print("Після гальмування (-50):", car)
    car.brake(30)
    print("Після повної зупинки (-30):", car)


def demo_electric_car():
    print("\n--- 2. Демонстрація класу ElectricCar та @property ---")
    ev = ElectricCar("Tesla", "Model 3", 2024, speed=0, battery_level=20)
    print("Створено:", ev)

    ev.accelerate(60)
    print("Після прискорення (+60 км/год):", ev)

    print("Спроба встановити некоректний заряд (150%):")
    try:
        ev.battery_level = 150
    except ValueError as e:
        print("  Перехоплено помилку:", e)

    print("Спроба встановити некоректний заряд (-10%):")
    try:
        ev.battery_level = -10
    except ValueError as e:
        print("  Перехоплено помилку:", e)

    ev.battery_level = 1.0
    print("Встановлено заряд 1.0%:", ev)
    ev.accelerate(50)
    print("Після спроби розігнатися на +50 км/год:", ev)
    ev.accelerate(20)


def demo_comparable():
    print("\n--- 3. Демонстрація декоратора @comparable_by('year', 'speed') ---")
    c1 = Car("Ford", "Focus", 2018, 110)
    c2 = Car("Honda", "Civic", 2020, 90)
    c3 = Car("Mazda", "3", 2020, 120)
    c4 = Car("Skoda", "Octavia", 2020, 120)

    cars = [c3, c1, c2]
    print("Автомобілі для порівняння:")
    for c in cars:
        print(" ", c)

    print(f"\nc1 < c2 (2018 < 2020): {c1 < c2}")
    print(f"c2 < c3 (однаковий 2020 рік, швидкість 90 < 120): {c2 < c3}")
    print(f"c3 == c4 (однаковий 2020 рік та швидкість 120): {c3 == c4}")
    print(f"c3 >= c1: {c3 >= c1}")

    print("\nРезультат sorted(cars):")
    for c in sorted(cars):
        print(" ", c)


def interactive_mode():
    print("\n--- 4. Інтерактивний режим створення авто ---")
    try:
        car_type = input("Тип авто (1 — звичайне Car, 2 — електрокар ElectricCar): ").strip()
        make = input("Марка (напр. BMW): ").strip() or "BMW"
        model = input("Модель (напр. i4): ").strip() or "i4"
        year = int(input("Рік випуску (напр. 2023): ").strip() or "2023")
        speed = float(input("Початкова швидкість (км/год): ").strip() or "0")

        if car_type == '2':
            battery = float(input("Рівень батареї (0-100%): ").strip() or "80")
            vehicle = ElectricCar(make, model, year, speed, battery)
        else:
            vehicle = Car(make, model, year, speed)

        print("\nСтворено об'єкт:", vehicle)
        acc = float(input("На скільки прискорити (км/год)?: ").strip() or "20")
        vehicle.accelerate(acc)
        print("Після прискорення:", vehicle)

        brk = float(input("На скільки загальмувати (км/год)?: ").strip() or "10")
        vehicle.brake(brk)
        print("Після гальмування:", vehicle)
    except ValueError as e:
        print("Помилка введення даних:", e)


def main():
    while True:
        print("\n==========================================")
        print("   МЕНЮ ЛАБОРАТОРНОЇ РОБОТИ №5 (Варіант 1)")
        print("==========================================")
        print("1. Тест базового класу Car (accelerate / brake)")
        print("2. Тест ElectricCar та валідації @property battery_level")
        print("3. Тест декоратора @comparable_by('year', 'speed')")
        print("4. Створити власний автомобіль та протестувати")
        print("0. Вихід")
        print("==========================================")

        choice = input("Оберіть пункт меню (0-4): ").strip()

        if choice == '1':
            demo_car()
        elif choice == '2':
            demo_electric_car()
        elif choice == '3':
            demo_comparable()
        elif choice == '4':
            interactive_mode()
        elif choice == '0':
            print("Роботу завершено.")
            break
        else:
            print("Некоректний вибір. Введіть число від 0 до 4.")


if __name__ == "__main__":
    main()