import tkinter as tk


class BankApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Банковский Терминал")
        self.root.configure(background="#eeeeee")
        self.root.resizable(False, False)

        services = {
            "Оформление кредита": 1,
            "Операции с картами": 2,
            "Платежи": 3,
            "Вклады": 4,
            "Обмен валюты": 5,
        }

        for text, window_num in services.items():
            btn = tk.Button(
                root,
                text=text,
                background="#dc143c",
                foreground="white",
                command=lambda n=window_num: self.update_label(n),
            )
            btn.pack(fill="x", padx=20, pady=5)

        self.label = tk.Label(
            root, text="Выберите услугу", background="#6495ed", width=30, height=2
        )
        self.label.pack(pady=20)

    def update_label(self, window_number):
        self.label.config(text=f"Пройдите в окно № {window_number}")


if __name__ == "__main__":
    root = tk.Tk()
    app = BankApp(root)
    root.mainloop()
