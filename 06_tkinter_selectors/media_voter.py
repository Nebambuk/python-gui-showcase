import tkinter as tk


class MediaVoterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Опрос: Кинопредпочтения")
        self.root.geometry("400x450")

        genres = ["Боевик", "Комедия", "Ужасы", "Драма", "Фантастика"]

        # Множественный выбор
        tk.Label(
            root, text="Какие жанры вы смотрите?", font=("Arial", 12, "bold")
        ).pack(pady=10)
        self.check_vars = {}
        for genre in genres:
            var = tk.BooleanVar()
            cb = tk.Checkbutton(
                root, text=genre, variable=var, command=self.update_display
            )
            cb.pack(anchor="w", padx=50)
            self.check_vars[genre] = var

        # Одиночный выбор
        tk.Label(
            root, text="\nВаш самый любимый жанр?", font=("Arial", 12, "bold")
        ).pack(pady=10)
        self.radio_var = tk.StringVar(value="Не выбрано")
        for genre in genres:
            rb = tk.Radiobutton(
                root,
                text=genre,
                variable=self.radio_var,
                value=genre,
                command=self.update_display,
            )
            rb.pack(anchor="w", padx=50)

        self.result_display = tk.Text(root, height=5, width=40, bg="#f0f0f0")
        self.result_display.pack(pady=20, padx=20)

    def update_display(self):
        selected_genres = [genre for genre, var in self.check_vars.items() if var.get()]
        favorite = self.radio_var.get()

        text = "Вы смотрите: " + (
            ", ".join(selected_genres) if selected_genres else "ничего"
        )
        text += f"\nВаш фаворит: {favorite}"

        self.result_display.delete("1.0", tk.END)
        self.result_display.insert("1.0", text)


if __name__ == "__main__":
    root = tk.Tk()
    app = MediaVoterApp(root)
    root.mainloop()
