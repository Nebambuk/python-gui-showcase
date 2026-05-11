import turtle
import random


def draw_snowflakes(t: turtle.Turtle, count: int = 50):
    t.hideturtle()
    t.pensize(2)
    t.pencolor("white")

    for _ in range(count):
        t.penup()
        x = random.randint(-400, 400)
        y = random.randint(-400, 400)
        t.goto(x, y)
        t.pendown()

        snow_size = random.randint(5, 15)
        for _ in range(6):
            t.forward(snow_size)
            t.backward(snow_size)
            t.right(60)


def main():
    screen = turtle.Screen()
    screen.setup(width=800, height=600)
    screen.bgcolor("lightpink")
    screen.tracer(0)

    t = turtle.Turtle()

    draw_snowflakes(t)

    screen.update()
    screen.exitonclick()


if __name__ == "__main__":
    main()
