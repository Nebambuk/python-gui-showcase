import math
import turtle
import random

HYPOTENUSE = math.sqrt(25**2 + 25**2)


def get_random_color() -> str:
    r = random.randint(180, 255)
    g = random.randint(180, 255)
    b = random.randint(180, 255)

    return f"#{r:02x}{g:02x}{b:02x}"


def draw_0(t: turtle.Turtle):
    t.backward(25)
    t.left(90)
    t.forward(50)
    t.right(90)
    t.forward(25)
    t.right(90)
    t.forward(50)
    t.right(90)
    t.forward(25)
    t.right(180)


def draw_1(t: turtle.Turtle):
    t.left(90)
    t.forward(50)
    t.left(135)
    t.forward(HYPOTENUSE)
    t.left(135)


def draw_2(t: turtle.Turtle):
    t.backward(25)
    t.left(45)
    t.forward(HYPOTENUSE)
    t.left(45)
    t.forward(25)
    t.left(90)
    t.forward(25)
    t.left(180)


def draw_3(t: turtle.Turtle):
    t.penup()
    t.backward(25)
    t.pendown()
    t.left(45)
    t.forward(HYPOTENUSE)
    t.right(45)
    t.backward(25)
    t.left(45)
    t.forward(HYPOTENUSE)
    t.right(45)
    t.backward(25)


def draw_4(t: turtle.Turtle):
    t.left(90)
    t.forward(50)
    t.penup()
    t.backward(25)
    t.pendown()
    t.left(90)
    t.forward(25)
    t.right(90)
    t.forward(25)
    t.right(90)


def draw_5(t: turtle.Turtle):
    t.penup()
    t.backward(25)
    t.pendown()
    t.forward(25)
    t.left(90)
    t.forward(25)
    t.left(90)
    t.forward(25)
    t.right(90)
    t.forward(25)
    t.right(90)
    t.forward(25)


def draw_6(t: turtle.Turtle):
    t.penup()
    t.left(90)
    t.forward(50)
    t.pendown()
    t.left(90)
    t.forward(25)
    t.left(90)
    t.forward(50)
    t.left(90)
    t.forward(25)
    t.left(90)
    t.forward(25)
    t.left(90)
    t.forward(25)
    t.right(180)


def draw_7(t: turtle.Turtle):
    t.penup()
    t.backward(25)
    t.left(90)
    t.forward(50)
    t.right(90)
    t.pendown()
    t.forward(25)
    t.right(110)
    t.forward(math.sqrt(25**2 + 50**2))
    t.right(250)


def draw_8(t: turtle.Turtle):
    t.left(90)
    t.forward(50)
    t.left(90)
    t.forward(25)
    t.left(90)
    t.forward(25)
    t.left(90)
    t.forward(25)
    t.penup()
    t.backward(25)
    t.pendown()
    t.right(90)
    t.forward(25)
    t.left(90)
    t.forward(25)


def draw_9(t: turtle.Turtle):
    t.backward(25)
    t.penup()
    t.forward(25)
    t.pendown()
    t.left(90)
    t.forward(50)
    t.left(90)
    t.forward(25)
    t.left(90)
    t.forward(25)
    t.left(90)
    t.forward(25)


DIGIT_DRAWER = {
    "0": draw_0,
    "1": draw_1,
    "2": draw_2,
    "3": draw_3,
    "4": draw_4,
    "5": draw_5,
    "6": draw_6,
    "7": draw_7,
    "8": draw_8,
    "9": draw_9,
}


def main():
    screen = turtle.Screen()
    screen.bgcolor("#18191b")

    zip_code = screen.textinput("Mail Index", "Enter mail index (digits only):")
    if not zip_code or not zip_code.isdigit():
        return

    t = turtle.Turtle()
    t.pensize(2)
    t.speed(0)

    start_x = -150
    for idx, digit in enumerate(zip_code):
        t.color(get_random_color())

        t.penup()
        t.goto(start_x + (idx * 50), 0)
        t.pendown()

        t.setheading(0)
        DIGIT_DRAWER[digit](t)

    t.hideturtle()
    screen.exitonclick()


if __name__ == "__main__":
    main()
