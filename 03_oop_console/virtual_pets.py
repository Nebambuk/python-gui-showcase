import random
import os

MAIN_MENU = """
1. Добавить животное
2. Посчитать количество
3. Вывести информацию про животное
4. Вывести средний уровень настроения
5. Действие с животным
6. Выход
"""


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


class Animal:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
        self.mood_level = random.randint(0, 6)

    def eat(self):
        self.mood_level += random.randint(2, 6)
        print(f"{self.name} вкусно поел(а). Настроение поднялось!")

    def sleep(self):
        self.mood_level += random.randint(1, 6)
        print(f"{self.name} поспал(а). Сил стало больше!")

    def miss(self):
        self.mood_level -= random.randint(0, 1)
        print(f"{self.name} скучает по вам...")

    def be_ill(self):
        self.mood_level -= random.randint(0, 3)
        print(f"{self.name} приболел(а). Нужно больше внимания.")


class Cat(Animal):
    all_cats = []

    def __init__(self, name: str, age: int):
        super().__init__(name, age)
        Cat.all_cats.append(self)

    def __str__(self):
        return (
            f"Кошка {self.name} | Возраст: {self.age} | Настроение: {self.mood_level}"
        )

    def play(self):
        self.mood_level += random.randint(3, 6)
        print(f"{self.name} поиграл(а) с лазерной указкой!")


class Dog(Animal):
    all_dogs = []

    def __init__(self, name: str, age: int):
        super().__init__(name, age)
        Dog.all_dogs.append(self)

    def __str__(self):
        return (
            f"Собака {self.name} | Возраст: {self.age} | Настроение: {self.mood_level}"
        )

    def walk(self):
        self.mood_level += random.randint(2, 6)
        print(f"{self.name} в восторге от прогулки!")


def get_all_pets():
    """Возвращает общий список всех животных."""
    return Cat.all_cats + Dog.all_dogs


def find_pet_by_name(name: str):
    for pet in get_all_pets():
        if pet.name.lower() == name.lower():
            return pet
    return None


def main():
    while True:
        print(MAIN_MENU)
        choice = input("Меню > ")

        match choice:
            case "1":
                print("\n1. Кошка\n2. Собака")
                type_choice = input("Кого добавить? > ")
                name = input("Имя животного: ")
                try:
                    age = int(input("Возраст: "))
                    if type_choice == "1":
                        Cat(name, age)
                    else:
                        Dog(name, age)
                    print(f"\n{name} успешно добавлен(а)!")
                except ValueError:
                    print("Ошибка: возраст должен быть числом.")

            case "2":
                print(f"\nКошек: {len(Cat.all_cats)}")
                print(f"Собак: {len(Dog.all_dogs)}")

            case "3":
                name = input("\nВведите имя животного: ")
                pet = find_pet_by_name(name)
                if pet:
                    print(f"\nИнформация: {pet}")
                else:
                    print("\nЖивотное не найдено.")

            case "4":
                cats_mood = (
                    sum(c.mood_level for c in Cat.all_cats) / len(Cat.all_cats)
                    if Cat.all_cats
                    else 0
                )
                dogs_mood = (
                    sum(d.mood_level for d in Dog.all_dogs) / len(Dog.all_dogs)
                    if Dog.all_dogs
                    else 0
                )
                print(f"\nСреднее настроение кошек: {cats_mood:.1f}")
                print(f"Среднее настроение собак: {dogs_mood:.1f}")

            case "5":
                name = input("\nВведите имя животного для действия: ")
                pet = find_pet_by_name(name)

                if not pet:
                    print("Животное не найдено.")
                    continue

                print(
                    "\n1. Покормить\n2. Положить спать\n3. Игнорировать (заставить скучать)\n4. Заболеть"
                )

                special_act = "Поиграть" if isinstance(pet, Cat) else "Погулять"
                print(f"5. {special_act}")

                act = input(f"Выберите действие для {pet.name} > ")

                match act:
                    case "1":
                        pet.eat()
                    case "2":
                        pet.sleep()
                    case "3":
                        pet.miss()
                    case "4":
                        pet.be_ill()
                    case "5":
                        if isinstance(pet, Cat):
                            pet.play()
                        else:
                            pet.walk()
                    case _:
                        print("Неверное действие.")

            case "6":
                print("Выход из программы...")
                break

            case _:
                print("Неверный пункт меню!")

        input("\nНажмите Enter, чтобы продолжить...")
        clear_screen()


if __name__ == "__main__":
    main()
