import turtle
import random
import time


def get_random_color() -> str:
    return f"#{random.randint(0, 0xFFFFFF):06x}"


def main():
    screen = turtle.Screen()
    screen.setup(width=600, height=600)
    screen.bgcolor("#18191b")
    screen.tracer(0)

    ball = turtle.Turtle()
    ball.shape("circle")
    ball.color("#cccccc")
    ball.penup()

    dx = random.randint(1, 7)
    dy = random.randint(1, 7)
    step_counter = 0

    while True:
        x, y = ball.position()

        if abs(x + dx) > 290:
            ball.color(get_random_color())
            dx *= -1
        if abs(y + dy) > 290:
            ball.color(get_random_color())
            dy *= -1

        if step_counter % 5 == 0:
            ball.pendown()
        else:
            ball.penup()

        ball.goto(x + dx, y + dy)
        step_counter += 1

        screen.update()
        time.sleep(0.01)


if __name__ == "__main__":
    main()
