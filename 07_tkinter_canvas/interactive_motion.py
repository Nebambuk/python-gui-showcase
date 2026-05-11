import tkinter as tk


class MotionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Следование за кликом")

        self.canvas = tk.Canvas(root, width=500, height=500, background="#18191b")
        self.canvas.pack()

        self.ball = self.canvas.create_oval(0, 0, 30, 30, fill="#00f", outline="white")

        self.target_x = 0
        self.target_y = 0

        self.canvas.bind("<Button-1>", self.set_target)
        self.update_animation()

    def set_target(self, event):
        self.target_x = event.x - 15
        self.target_y = event.y - 15

    def update_animation(self):
        curr_coords = self.canvas.coords(self.ball)
        curr_x, curr_y = curr_coords[0], curr_coords[1]

        dx = dy = 0
        speed = 3

        if abs(self.target_x - curr_x) > speed:
            dx = speed if self.target_x > curr_x else -speed
        if abs(self.target_y - curr_y) > speed:
            dy = speed if self.target_y > curr_y else -speed

        self.canvas.move(self.ball, dx, dy)

        self.root.after(10, self.update_animation)


if __name__ == "__main__":
    root = tk.Tk()
    app = MotionApp(root)
    root.mainloop()
