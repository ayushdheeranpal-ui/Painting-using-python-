import turtle

import colorgram
import random
from turtle import Turtle ,Screen

rgb_color=[]
colors=colorgram.extract("image.jpg",50)
timmy=Turtle()
screen=Screen()
def colorize(colors):
    turtle.colormode(255)
    random_color=random.choice(colors)
    return random_color

for color in colors:
    r=color.rgb.r
    g=color.rgb.g
    b=color.rgb.b
    new_color=(r,g,b)
    rgb_color.append(new_color)
timmy.hideturtle()
timmy.penup()
timmy.setposition(-600,-300)
coordinate_x=-600
coordinate_y=-300
result=True
while result:
    for key in range(-600,600,30):
        timmy.speed(0)
        timmy.dot(15,colorize(rgb_color))
        timmy.setposition(coordinate_x,coordinate_y)
        coordinate_x+=30
    if coordinate_y>=300:
        result=False
    coordinate_x = -600
    coordinate_y+=30
screen.exitonclick()