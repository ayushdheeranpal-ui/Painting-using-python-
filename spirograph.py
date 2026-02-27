import turtle
from turtle import Turtle,Screen
import random
def color():
    turtle.colormode(255)
    r = random.randrange(0, 255)
    g= random.randrange(0, 255)
    b = random.randrange(0, 255)
    tup = (r, g, b)
    return tup


timmy=Turtle()
screen=Screen()
angle=5
range_of=int(360/angle)
for key in range(range_of):
    timmy.pensize(2)
    timmy.pencolor(color())
    timmy.speed(0)
    timmy.circle(160)
    timmy.left(angle)
screen.exitonclick()