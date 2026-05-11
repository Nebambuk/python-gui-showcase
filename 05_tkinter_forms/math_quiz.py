import tkinter as tk
import random


class MathQuiz:
    def __init__(self, root):
        self.root = root
        self.root.title("Математический тренажер")

        self.questions = []
        self.entries = []
        self.answers = []

        for i in range(5):
            q_text, correct_ans = self.create_question()

            lbl = tk.Label(root, text=f"{q_text} = ", font=("Arial", 12))
            lbl.grid(row=i, column=0, padx=10, pady=5, sticky="e")

            entry = tk.Entry(root, width=10)
            entry.grid(row=i, column=1, padx=10, pady=5)

            self.entries.append(entry)
            self.answers.append(correct_ans)

        self.btn_check = tk.Button(root, text="Проверить", command=self.check_answers)
        self.btn_check.grid(row=5, column=0, columnspan=2, pady=15)

    def create_question(self):
        act = random.choice(["+", "-", "*"])
        if act == "+":
            a, b = random.randint(1, 100), random.randint(1, 100)
            return f"{a} + {b}", str(a + b)
        elif act == "-":
            a, b = random.randint(1, 100), random.randint(1, 100)
            return f"{a} - {b}", str(a - b)
        else:
            a, b = random.randint(1, 15), random.randint(1, 15)
            return f"{a} * {b}", str(a * b)

    def check_answers(self):
        for i, entry in enumerate(self.entries):
            user_val = entry.get().strip()
            if user_val == self.answers[i]:
                entry.config(bg="#7fff00")
            else:
                entry.config(bg="#ff4d4d")


if __name__ == "__main__":
    root = tk.Tk()
    app = MathQuiz(root)
    root.mainloop()
