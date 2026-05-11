import tkinter as tk
from tkinter import font as tkfont


class MiniTextEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Mini Editor")
        self.root.geometry("600x500")

        self.current_family = "Arial"
        self.current_size = 14
        self.current_weight = "normal"
        self.current_slant = "roman"

        self.text_area = tk.Text(root, font=(self.current_family, self.current_size))
        self.text_area.pack(expand=True, fill="both")

        self.create_menu()

    def create_menu(self):
        menubar = tk.Menu(self.root)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(
            label="Очистить", command=lambda: self.text_area.delete("1.0", tk.END)
        )
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.root.quit)
        menubar.add_cascade(label="Файл", menu=file_menu)

        font_menu = tk.Menu(menubar, tearoff=0)
        for f in ["Arial", "Courier", "Times New Roman", "Verdana"]:
            font_menu.add_command(
                label=f, command=lambda name=f: self.change_font(family=name)
            )
        menubar.add_cascade(label="Шрифт", menu=font_menu)

        style_menu = tk.Menu(menubar, tearoff=0)
        style_menu.add_command(
            label="Жирный", command=lambda: self.change_font(weight="bold")
        )
        style_menu.add_command(
            label="Курсив", command=lambda: self.change_font(slant="italic")
        )
        style_menu.add_command(
            label="Обычный",
            command=lambda: self.change_font(weight="normal", slant="roman"),
        )
        menubar.add_cascade(label="Стиль", menu=style_menu)

        color_menu = tk.Menu(menubar, tearoff=0)
        colors = {
            "Черный": "black",
            "Синий": "blue",
            "Красный": "red",
            "Зеленый": "green",
        }
        for name, code in colors.items():
            color_menu.add_command(
                label=name, command=lambda c=code: self.text_area.config(fg=c)
            )
        menubar.add_cascade(label="Цвет текста", menu=color_menu)

        self.root.config(menu=menubar)

    def change_font(self, family=None, weight=None, slant=None):
        if family:
            self.current_family = family
        if weight:
            self.current_weight = weight
        if slant:
            self.current_slant = slant

        new_font = tkfont.Font(
            family=self.current_family,
            size=self.current_size,
            weight=self.current_weight,
            slant=self.current_slant,
        )
        self.text_area.configure(font=new_font)


if __name__ == "__main__":
    root = tk.Tk()
    editor = MiniTextEditor(root)
    root.mainloop()
