import turtle
from turtle import Turtle,Screen
import random
turtle.colormode(255)
timmy=Turtle()
screen=Screen()
turn=[90,270,360,180,0]
for key in range(2000):
    num1 = random.randrange(0, 255)
    num2 = random.randrange(0, 255)
    num3 = random.randrange(0, 255)
    timmy.speed(0)
    side_turn=random.choice(turn)
    tup=(num1,num2,num3)
    timmy.pencolor(tup)
    timmy.pensize(20)
    timmy.forward(40)
    timmy.left(side_turn)
screen.exitonclick()