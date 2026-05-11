import turtle
import random


def get_random_color() -> str:
    return f"#{random.randint(0, 0xFFFFFF):06x}"


class BouncingTurtle:
    def __init__(self, base_speed: int):
        self.t = turtle.Turtle()
        self.t.shape("turtle")
        self.t.color(get_random_color())
        self.t.penup()
        self.t.speed(0)

        start_x = random.randint(40, 290)
        start_y = random.randint(40, 290)
        self.t.goto(start_x, start_y)

        self.dx = base_speed + random.randint(1, 5)
        self.dy = base_speed + random.randint(1, 5)

    def move(self, target_turtle: turtle.Turtle):
        x, y = self.t.position()

        if abs(x + self.dx) > 290:
            self.dx *= -1
        if abs(y + self.dy) > 290:
            self.dy *= -1

        if abs(x) < 40 and abs(y) < 40:
            self.t.color("green")

        self.t.goto(x + self.dx, y + self.dy)


def main():
    screen = turtle.Screen()
    screen.setup(width=600, height=600)
    screen.bgcolor("#18191b")

    apple = turtle.Turtle()
    apple.penup()
    apple.goto(0, 0)
    apple.color("green")
    apple.dot(80)
    apple.hideturtle()

    turtles_count = 5
    pack = [BouncingTurtle(base_speed=i) for i in range(turtles_count)]

    while True:
        for bouncy_t in pack:
            bouncy_t.move(apple)

        screen.update()


if __name__ == "__main__":
    main()
