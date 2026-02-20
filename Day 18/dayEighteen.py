from turtle import Turtle, Screen
from random import random, randint, choice

def createTurtle():
    turt = Turtle()
    turt.shape("turtle")
    turt.color("red")
    return turt

def challengeOne(screen):
    """
    Draws a square
    """
    screen.clear()
    timmy = createTurtle()
    for i in range(4):
        timmy.fd(100)
        timmy.rt(90)

def challengeTwo(screen):
    """
    Draw a dashed Line
    """
    screen.clear()
    
    tim = createTurtle()
    tim.color("blue")
    for i in range(15):
       if(i%2 != 0):
           tim.fd(10)
       else:
           tim.up()
           tim.forward(10)
           tim.down()

def challengeThree(screen):
    '''
    Draw triangle, square, pentagon,
    hexagon, octagon, nonagon, and
    decagon, each with a different color
    '''
    screen.clear()
    
    tim = createTurtle()
    for sides in range(3,11):
        print(sides)
        tim.color(random(), random(), random())
        angle = 360/sides
        for _ in range(sides):
            tim.forward(100)
            tim.rt(angle)

def challengeFour(screen):
    '''
    Random walk
    '''
    screen.clear()
    tim = createTurtle()
    tim.pensize(5)
    tim.speed(3)
    directions = [0, 90, 180, 270]
    
    for _ in range(100):
        tim.color(random(), random(), random())
        tim.setheading(choice(directions))
        tim.forward(30)
        
def challengeFive(screen):
    '''
    Draw Spirograph
    '''
    screen.clear()
    tim = createTurtle()
    tim.pensize(3)
    tim.speed(0)
    for i in range(0, 360, 10):
        tim.setheading(i)
        tim.color(random(), random(), random())
        tim.circle(100)

def hirstPaint(screen):
    sHeight = screen.window_height()
    sWidth = screen.window_width()
    hIncrease = (sHeight)/10
    wIncrease = (sWidth)/10
    tim = createTurtle()
    tim.speed(0)
    #Start pos
    startX = -sWidth/2 + 30
    curX = startX
    startY = -sHeight/2 + 30
    curY = startY
    for i in range(100):
        #Move Turtle
        if(i == 0):
            tim.up()
            tim.goto(curX, curY)
            tim.down()
        elif(curX+120 <= sWidth/2):
            curX += wIncrease
            tim.up()
            tim.goto(curX, curY)
            tim.down()
        else:
            curX = startX
            curY += hIncrease
            tim.up()
            tim.goto(curX, curY)
            tim.down()
        tim.color(random(), random(), random())
        #Draw circle
        tim.begin_fill()
        tim.circle(30)
        tim.end_fill()
        
    
    
if __name__ == "__main__":
    screen = Screen()
    #challengeOne(screen)
    #challengeTwo(screen)
    #challengeThree(screen)
    #challengeFour(screen)
    #challengeFive(screen)
    hirstPaint(screen)
    screen.exitonclick()