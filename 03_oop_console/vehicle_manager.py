import os
import random
import string

MENU = """
1. Добавить новый автомобиль
2. Удалить автомобиль
3. Информация об автомобиле
4. Редактировать информацию
5. Показать все автомобили
6. Действие с автомобилем
7. Выход
"""


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def generate_license_plate() -> str:
    letters = "".join(random.choices(string.ascii_uppercase, k=3))
    numbers = "".join(random.choices(string.digits, k=3))
    return f"{letters[0]}{numbers}{letters[1:]}"


class Vehicle:
    def __init__(self, speed: int, color: str, model: str, plate: str):
        self.speed = speed
        self.color = color
        self.model = model
        self.plate = plate
        self.status = "stopped"

    def __str__(self) -> str:
        return f"[{self.plate}] {self.model} | Цвет: {self.color} | Скорость: {self.speed} | Статус: {self.status}"

    def beep(self):
        print(f"{self.model} [{self.plate}]: Би-бип!")

    def start(self):
        self.status = "started"
        print(f"Автомобиль {self.model} завелся.")

    def stop(self):
        self.status = "stopped"
        print(f"Автомобиль {self.model} заглушен.")


def main():
    garage = [
        Vehicle(
            random.randint(100, 300),
            "gold",
            "Aston Martin Silverado",
            generate_license_plate(),
        ),
        Vehicle(
            random.randint(100, 300),
            "orchid",
            "Land Rover Colorado",
            generate_license_plate(),
        ),
        Vehicle(
            random.randint(100, 300),
            "teal",
            "Honda Land Cruiser",
            generate_license_plate(),
        ),
    ]

    while True:
        print(MENU)
        try:
            choice = int(input("Меню > "))
        except ValueError:
            print("Ошибка: введите число!")
            input("Нажмите Enter для продолжения...")
            clear_screen()
            continue

        match choice:
            case 1:
                speed = int(input("Скорость > "))
                color = input("Цвет > ")
                model = input("Марка/Модель > ")
                plate = input("Номер > ")
                garage.append(Vehicle(speed, color, model, plate))
                print("Автомобиль добавлен!")

            case 2:
                for i, veh in enumerate(garage, 1):
                    print(f"{i}: {veh}")
                idx = int(input("\nВыберите номер для удаления > ")) - 1
                if 0 <= idx < len(garage):
                    confirm = input(f"Удалить {garage[idx].model}? (y/n): ")
                    if confirm.lower() == "y":
                        del garage[idx]
                        print("Удалено.")

            case 3:
                for i, veh in enumerate(garage, 1):
                    print(f"{i}: {veh.model} ({veh.plate})")
                idx = int(input("\nВыберите автомобиль > ")) - 1
                if 0 <= idx < len(garage):
                    print("\n", garage[idx])

            case 4:
                for i, veh in enumerate(garage, 1):
                    print(f"{i}: {veh}")
                idx = int(input("\nВыберите автомобиль > ")) - 1

                if 0 <= idx < len(garage):
                    print("\n1. Скорость\n2. Цвет\n3. Номер")
                    edit_choice = int(input("Что изменить? > "))

                    if edit_choice == 1:
                        garage[idx].speed = int(input("Новая скорость > "))
                    elif edit_choice == 2:
                        garage[idx].color = input("Новый цвет > ")
                    elif edit_choice == 3:
                        garage[idx].plate = input("Новый номер > ")
                    print("Успешно изменено!")

            case 5:
                for i, veh in enumerate(garage, 1):
                    print(f"{i}: {veh}")

            case 6:
                for i, veh in enumerate(garage, 1):
                    print(f"{i}: {veh}")
                idx = int(input("\nВыберите автомобиль > ")) - 1

                if 0 <= idx < len(garage):
                    print("\n1. Посигналить\n2. Завести\n3. Заглушить")
                    act_choice = int(input("Действие > "))

                    if act_choice == 1:
                        garage[idx].beep()
                    elif act_choice == 2:
                        garage[idx].start()
                    elif act_choice == 3:
                        garage[idx].stop()

            case 7:
                break

            case _:
                print("Неверный пункт меню!")

        input("\nНажмите Enter для продолжения...")
        clear_screen()


if __name__ == "__main__":
    main()
