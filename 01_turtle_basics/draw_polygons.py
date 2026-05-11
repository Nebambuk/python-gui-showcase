import turtle


def draw_polygon(t: turtle.Turtle, size: int, sides: int):
    t.pendown()
    t.begin_fill()
    t.color("black", "blue")

    for _ in range(sides):
        t.forward(size)
        t.left(360 / sides)

    t.end_fill()
    t.penup()


def main():
    screen = turtle.Screen()
    screen.title("Polygons Drawing")

    t = turtle.Turtle()
    t.pensize(3)
    t.penup()

    # Список фигур: координаты (x, y) и количество сторон
    figures = [
        (-100, -50, 9),
        (-150, -50, 4),
        (-200, -50, 5),
        (-100, 50, 6),
        (-150, 50, 8),
        (-200, 50, 3),
    ]

    for x, y, sides in figures:
        t.goto(x, y)
        draw_polygon(t, size=20, sides=sides)

    screen.exitonclick()


if __name__ == "__main__":
    main()
