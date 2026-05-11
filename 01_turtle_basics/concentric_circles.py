import turtle
import random


def get_random_color() -> str:
    return f"#{random.randint(0, 0xFFFFFF):06x}"


def main():
    screen = turtle.Screen()
    screen.bgcolor("#18191b")

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.pensize(2)

    t.penup()
    t.goto(0, -160)
    t.pendown()

    radius = 160
    for _ in range(40):
        t.color(get_random_color())
        t.circle(radius)

        t.penup()
        t.left(90)
        t.forward(4)
        t.right(90)
        t.pendown()

        radius -= 4

    screen.exitonclick()


if __name__ == "__main__":
    main()
