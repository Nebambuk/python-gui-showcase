import tkinter as tk
from datetime import datetime


class MetricsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Анкета пользователя")
        self.root.geometry("350x480")
        self.root.config(padx=20, pady=20)

        metrics = [
            ("Рост (см)", 140, 200, 170),
            ("Вес (кг)", 40, 120, 70),
            ("Год рождения", 1950, 2024, 2000),
        ]

        self.scales = {}

        for label, start, end, default in metrics:
            tk.Label(root, text=label, font=("Arial", 10)).pack(anchor="w")

            scl = tk.Scale(root, from_=start, to=end, orient=tk.HORIZONTAL, length=300)

            scl.set(default)
            scl.pack(pady=(0, 15))

            self.scales[label] = scl

        tk.Button(
            root, text="Показать результат", command=self.display_info, height=2
        ).pack(pady=10)

        self.lbl_result = tk.Label(
            root, text="", font=("Arial", 10, "italic"), justify="left"
        )

        self.lbl_result.pack(pady=10)

    def calculate_bmi(self, weight, height_cm):
        height_m = height_cm / 100
        bmi = weight / (height_m**2)
        return round(bmi, 1)

    def bmi_status(self, bmi):
        if bmi < 18.5:
            return "Недостаточный вес"
        elif bmi < 25:
            return "Нормальный вес"
        elif bmi < 30:
            return "Избыточный вес"
        else:
            return "Ожирение"

    def display_info(self):
        height = self.scales["Рост (см)"].get()
        weight = self.scales["Вес (кг)"].get()
        birth_year = self.scales["Год рождения"].get()

        current_year = datetime.now().year
        age = current_year - birth_year

        bmi = self.calculate_bmi(weight, height)
        status = self.bmi_status(bmi)

        res = (
            f"Ваши данные:\n"
            f"• Рост: {height} см\n"
            f"• Вес: {weight} кг\n"
            f"• Возраст: {age} лет\n\n"
            f"ИМТ: {bmi}\n"
            f"Категория: {status}"
        )

        self.lbl_result.config(text=res)


if __name__ == "__main__":
    root = tk.Tk()
    app = MetricsApp(root)
    root.mainloop()
