import turtle
import random


def get_random_color() -> str:
    return f"#{random.randint(0, 0xFFFFFF):06x}"


def draw_star_figure(t: turtle.Turtle, size: int):
    t.color(get_random_color())
    for _ in range(5):
        t.left(72)
        t.forward(size)


def main():
    screen = turtle.Screen()
    screen.bgcolor("#18191b")

    t = turtle.Turtle()
    t.hideturtle()
    t.pensize(2)
    t.speed(0)

    current_size = 10
    for _ in range(60):
        t.right(10)
        draw_star_figure(t, current_size)
        current_size += 2

    screen.exitonclick()


if __name__ == "__main__":
    main()
