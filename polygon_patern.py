# elif score%20==0 and score!=0:
    #     timmy.left(90)
    # if score % 2 == 0:
    #     timmy.forward(number)
    #     timmy.penup()
    # else:
    #     timmy.forward(number)
    #     timmy.pendown()
from turtle import Turtle,Screen
import random
timmy=Turtle()
my_screen=Screen()
color_list=["red","green","blue","yellow","orange","purple","pink","black", "grey","cyan","magenta","brown"]
# result=True
# number=100
# angle=180
# num=1
# side=3
# while result:
#     colour=random.choice(color_list)
#     timmy.color(colour)
#     angle=(angle*num)/side
#     main_angle=180-angle
#     if side>10:
#         result=False
#     new_score=0
#     while not new_score==side:
#         timmy.forward(number)
#         timmy.left(main_angle)
#         new_score+=1
#     angle=180
#     side+=1
#     num+=1
def draw_shape_right(num_side):
    angle=360/num_side
    for key in range(num_side):
        timmy.forward(100)
        timmy.right(angle)
def draw_shape_left(num_side):
    angle=360/num_side
    for key in range(num_side):
        timmy.forward(100)
        timmy.left(angle)
for side in range(3,11):
    color=random.choice(color_list)
    timmy.color(color)
    draw_shape_right(side)
for side in range(3,11):
    color=random.choice(color_list)
    timmy.color(color)
    draw_shape_left(side)
my_screen.exitonclick()
