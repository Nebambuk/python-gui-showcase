import turtle
import random


def get_random_color() -> str:
    r = random.randint(180, 255)
    g = random.randint(180, 255)
    b = random.randint(180, 255)

    return f"#{r:02x}{g:02x}{b:02x}"


def draw_stars(t: turtle.Turtle, count: int):
    t.hideturtle()
    t.pensize(2)
    for _ in range(count):
        t.color(get_random_color())
        t.penup()

        x = random.randint(-400, 400)
        y = random.randint(-400, 400)
        t.goto(x, y)

        t.pendown()
        t.dot(random.randint(20, 50))


def main():
    screen = turtle.Screen()
    screen.setup(width=800, height=600)
    screen.bgcolor("#18191b")

    user_input = screen.numinput(
        "Starry Sky", "Enter count of stars:", default=50, minval=1, maxval=500
    )
    count = int(user_input) if user_input else 50

    screen.tracer(0)

    t = turtle.Turtle()
    draw_stars(t, count)

    screen.update()
    screen.exitonclick()


if __name__ == "__main__":
    main()
