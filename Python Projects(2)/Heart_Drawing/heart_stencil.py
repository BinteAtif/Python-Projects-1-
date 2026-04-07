import turtle
import math

# Screen setup
screen = turtle.Screen()
screen.title("Filled Heart")
screen.bgcolor("black")
screen.setup(width=600, height=600)

# Turtle (pen) setup
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.color("red", "red")  # outline color, fill color
pen.pensize(1)

# Move to starting position
pen.penup()
pen.goto(0, -120)
pen.pendown()

# Begin filling the heart
pen.begin_fill()

# Draw heart using parametric equation
for t in range(361):
    angle = math.radians(t)
    x = 16 * math.sin(angle) ** 3
    y = (
        13 * math.cos(angle)
        - 5 * math.cos(2 * angle)
        - 2 * math.cos(3 * angle)
        - math.cos(4 * angle)
    )
    pen.goto(x * 15, y * 15)

pen.end_fill()

# Keep window open
turtle.done()
