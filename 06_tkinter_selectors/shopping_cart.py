import tkinter as tk
from tkinter import messagebox


class ShoppingCartApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Супермаркет")
        self.root.geometry("560x400")

        self.inventory = {
            "Молоко": 80,
            "Хлеб": 45,
            "Сыр": 350,
            "Яблоки": 120,
            "Кофе": 450,
            "Чай": 200,
        }
        self.cart_items = {}

        tk.Label(root, text="Доступные товары").grid(row=0, column=0)
        tk.Label(root, text="Корзина").grid(row=0, column=2)

        # Список доступных товаров
        self.list_available = tk.Listbox(
            root, selectmode=tk.MULTIPLE, height=10, width=25
        )
        for item in self.inventory:
            self.list_available.insert(tk.END, f"{item} ({self.inventory[item]}р.)")
        self.list_available.grid(row=1, column=0, padx=10, pady=5)

        btn_frame = tk.Frame(root)
        btn_frame.grid(row=1, column=1)
        tk.Button(btn_frame, text=" Добавить >> ", command=self.add_to_cart).pack(
            pady=5
        )
        tk.Button(btn_frame, text=" << Убрать ", command=self.remove_from_cart).pack(
            pady=5
        )

        # Список корзины
        self.list_cart = tk.Listbox(root, selectmode=tk.MULTIPLE, height=10, width=25)
        self.list_cart.grid(row=1, column=2, padx=10, pady=5)

        self.lbl_total = tk.Label(
            root, text="Итого: 0 руб.", font=("Arial", 12, "bold")
        )
        self.lbl_total.grid(row=2, column=0, columnspan=3, pady=20)

    def update_total(self):
        total = sum(self.cart_items.values())
        self.lbl_total.config(text=f"Итого: {total} руб.")

    def add_to_cart(self):
        selected_indices = self.list_available.curselection()
        if not selected_indices:
            return

        for i in reversed(selected_indices):
            entry = self.list_available.get(i)
            item_name = entry.split(" (")[0]

            # Переносим
            self.cart_items[item_name] = self.inventory[item_name]
            self.list_cart.insert(tk.END, entry)
            self.list_available.delete(i)

        self.update_total()

    def remove_from_cart(self):
        selected_indices = self.list_cart.curselection()
        if not selected_indices:
            return

        for i in reversed(selected_indices):
            entry = self.list_cart.get(i)
            item_name = entry.split(" (")[0]

            # Возвращаем
            del self.cart_items[item_name]
            self.list_available.insert(tk.END, entry)
            self.list_cart.delete(i)

        self.update_total()


if __name__ == "__main__":
    root = tk.Tk()
    app = ShoppingCartApp(root)
    root.mainloop()
