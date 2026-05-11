import tkinter as tk


class ClickerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Button")
        self.root.geometry("200x150")
        self.root.configure(background="#6495ed")

        self.counter = 0

        self.label = tk.Label(root, text="0", font=("Arial", 20, "bold"))
        self.label.pack(pady=10)

        self.btn_click = tk.Button(root, text="Клик!", command=self.increment)
        self.btn_click.pack(fill="x", padx=20)

        self.btn_reset = tk.Button(
            root, text="Сброс", background="#dc143c", command=self.reset
        )
        self.btn_reset.pack(fill="x", padx=20, pady=5)

    def increment(self):
        self.counter += 1
        self.label.config(text=str(self.counter))

    def reset(self):
        self.counter = 0
        self.label.config(text="0")


if __name__ == "__main__":
    root = tk.Tk()
    app = ClickerApp(root)
    root.mainloop()
