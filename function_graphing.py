



import math
import time
import turtle
import re
from tkinter import *
#if you are gonna use this code in some project please give me credit :)
# Create the turtle object and name it 'my_turtle'
#its in a scale of 50 so 1=50 2=100 etc
#screen setup
screen = turtle.Screen()



#the axises
x_axis = turtle.Turtle()
y_axis = turtle.Turtle()
line = turtle.Turtle()
numbers = turtle.Turtle()
numbers2 = turtle.Turtle()
line.hideturtle()


#to print the numbers on the axis
print_numbers = turtle.Turtle()

#printables
x_letter = "X"
y_letter = "Y"
alignment = "center"
font_style = ("Arial", 16, "normal")





# x axis config
x_axis.pencolor("red")
x_axis.pensize(3)

#config of the actual line
line.pencolor("blue")
line.pensize(3)

#config of y_axis
y_axis.pencolor("green")
y_axis.pensize(3)

#initializing the x axis the backward one has to be double of forward to actually make a line
def make_axis():
    x_axis.pendown()
    x_axis.backward(720)
    x_axis.forward(1440)
    x_axis.left(90)
    x_axis.penup()
    x_axis.forward(50)
    x_axis.pendown()
    x_axis.write(x_letter, move=False, align=alignment, font=font_style)
    x_axis.hideturtle()



    #initializin y axis

    y_axis.pendown()
    y_axis.left(90)
    y_axis.forward(720)
    y_axis.backward(1440)
    y_axis.right(90)
    y_axis.penup()
    y_axis.forward(50)
    y_axis.pendown()
    y_axis.write(y_letter, move=False, align=alignment, font=font_style)
    y_axis.hideturtle()

#make the axis numbers
def make_number():
    global numbers,numbers2
    dielik = 36
    numbers.goto(-792,0)
    numbers2.goto(0,-792)
    numbers2.left(90)
    for i in range(21):
        numbers.forward(dielik)
        numbers.left(90)
        numbers.forward(15)
        numbers.backward(30)
        numbers.forward(15)
        numbers.right(90)

    for a in range(21):
        numbers2.forward(dielik)
        numbers2.left(90)
        numbers2.forward(15)
        numbers2.backward(30)
        numbers2.forward(15)
        numbers2.right(90)


#input and getting the y intercept and slope
user_input = input("")
print(user_input)
matches = re.findall(r'-?\d*\.?\d+', user_input)
res = [float(x) if '.' in x else int(x) for x in matches]
slope = res[0]
y_intercept = res[1]




def graph_line():
    #remember scale 36
    global y_intercept, slope, line,user_input

    #defined vars to get 2 points and a x intercept
    x1 = 1
    x2= 10
    x3 = -10
    #first point gotta calculate it 
    y1 = (slope*x1) + y_intercept
    line.penup()
    #go to the point ale uz v skaly vacsej(aby nebolo mini)
    line.goto(x1*36, y1*36)
    line.pendown()

    #same thing len druhy point
    y2 = (slope*x2)+ y_intercept

    #got to the point
    line.goto(x2*36, y2*36)

    #go through the y intercept of the function
    line.goto(0,y_intercept*36)

    #we have to find the x intercept too IJUST INVENTED A FORMULA OMG OMG
    if slope == 0:
        return
    
    x_intercept = (y_intercept-y_intercept*2)/slope

    line.goto(x_intercept*36, 0)


    #something negative so it looks pretty:)

    y3 = (slope*x3) + y_intercept

    line.goto(x3*36, y3*36)




print(slope)
print(y_intercept)


#calling functiona
make_axis()
make_number()
graph_line()





screen.mainloop()