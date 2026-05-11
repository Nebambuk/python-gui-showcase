import tkinter as tk


class StoryGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Генератор историй")

        labels = [
            "Ваше имя:",
            "Любимое животное:",
            "Лучший друг:",
            "Любимая машина:",
            "Любимое блюдо:",
        ]

        self.inputs = []

        for i, text in enumerate(labels):
            tk.Label(root, text=text).grid(row=i, column=0, padx=10, pady=5, sticky="w")
            entry = tk.Entry(root, width=30)
            entry.grid(row=i, column=1, padx=10, pady=5)
            self.inputs.append(entry)

        self.btn = tk.Button(root, text="Создать рассказ", command=self.generate)
        self.btn.grid(row=5, column=0, columnspan=2, pady=10)

        self.result_text = tk.Text(root, width=45, height=10, font=("Arial", 10))
        self.result_text.grid(row=6, column=0, columnspan=2, padx=10, pady=10)

    def generate(self):
        data = [i.get() for i in self.inputs]
        story = (
            f"Жил-был {data[0]}. \n"
            f"У него был верный друг {data[2]}, который очень любил кушать {data[4]}. \n"
            f"Однажды они сели в {data[3]} и поехали заводить себе питомца — {data[1]}."
        )

        self.result_text.delete("1.0", tk.END)
        self.result_text.insert("1.0", story)


if __name__ == "__main__":
    root = tk.Tk()
    app = StoryGenerator(root)
    root.mainloop()
