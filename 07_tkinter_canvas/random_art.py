import tkinter as tk
import random


class RandomArtApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Генератор случайного искусства")

        self.canvas = tk.Canvas(root, width=600, height=500, background="#18191b")
        self.canvas.pack(pady=10)

        btn_frame = tk.Frame(root)
        btn_frame.pack(fill="x", padx=20)

        tk.Button(
            btn_frame, text="Случайная сцена", command=self.draw_random_scene
        ).pack(side="left", padx=5)
        tk.Button(
            btn_frame, text="Очистить", command=lambda: self.canvas.delete("all")
        ).pack(side="right", padx=5)

        self.draw_random_scene()

    def get_rand_color(self):
        return f"#{random.randint(0, 0xFFFFFF):06x}"

    def draw_random_scene(self):
        self.canvas.delete("all")
        scene_type = random.randint(1, 3)

        if scene_type == 1:  # Солнце и лучи
            self.canvas.create_oval(
                200, 150, 400, 350, fill="#ff8c00", outline="yellow", width=3
            )
        elif scene_type == 2:  # Домик
            self.canvas.create_rectangle(200, 250, 400, 450, fill="#7b3f00")  # Стены
            self.canvas.create_polygon(
                [200, 250, 300, 150, 400, 250], fill="#dc143c"
            )  # Крыша
            self.canvas.create_rectangle(270, 320, 330, 380, fill="#94bfe0")  # Окно
        else:  # Облака
            for i in range(5):
                offset = i * 40
                self.canvas.create_oval(
                    150 + offset, 200, 250 + offset, 280, fill="#94bfe0", outline=""
                )


if __name__ == "__main__":
    root = tk.Tk()
    app = RandomArtApp(root)
    root.mainloop()
