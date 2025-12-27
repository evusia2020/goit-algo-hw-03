import turtle


def koch_curve(t, length, level):
    if level == 0:
        t.forward(length)
    else:
        length /= 3
        koch_curve(t, length, level - 1)
        t.left(60)
        koch_curve(t, length, level - 1)
        t.right(120)
        koch_curve(t, length, level - 1)
        t.left(60)
        koch_curve(t, length, level - 1)


def koch_snowflake(level):
    screen = turtle.Screen()
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.color("blue")

    #Початкова позиція
    t.penup()
    t.goto(-200, 100)
    t.pendown()

    length = 400

    #Малюємо три сторони сніжинки
    for _ in range(3):
        koch_curve(t, length, level)
        t.right(120)

    t.hideturtle()
    screen.mainloop()


if __name__ == "__main__":
    level = int(input("Введіть рівень рекурсії (наприклад, 0–5): "))
    koch_snowflake(level)