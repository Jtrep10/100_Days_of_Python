#Etch-A-Sketch + Racing Project
from turtle import Turtle, Screen
import tkinter as tk
from tkinter import simpledialog, messagebox
from random import randint

# def launchEtchASketch(screen):
    
#     screen.listen()
#     screen.onkey(key="w", fun=moveForward)
#     screen.onkey(key="s", fun=moveBackwards)
#     screen.onkey(key="a", fun=counterClockwise)
#     screen.onkey(key="d", fun=clockwise)
#     screen.onkey(key="c", fun=clearDraw)
    

# def moveForward():
#     tim.forward(5)
    
# def moveBackwards():
#     tim.bk(5)

# def clearDraw():
#     tim.reset()
    
# def clockwise():
#     tim.rt(5)

# def counterClockwise():
#     tim.lt(5)

def createTurtles():
    startY = 140
    startX = -230
    turtles = []
    colors = ["red", "orange", "yellow", "green", "blue", "purple"]
    for c in colors:
        turt = Turtle(shape="turtle")
        turt.color(c)
        turt.up()
        turt.goto(startX, startY)
        startY -= 60
        turtles.append(turt)
    return turtles

def turtleRace():
    #create turtles
    turtles = createTurtles()
    hasWon = False
    while(not hasWon):
        for turt in turtles:
            turt.fd(randint(5,50))
            if(turt.pos()[0] > 250):
                return turt.color()[0]
    
if __name__ == "__main__":
    #create Screen
    screen = Screen()
    screen.setup(500, 400)
    
    cont = True
    
    while(cont):
        screen.clear()
        userBet = screen.textinput(title="Make Your Bet.", prompt="Which turtle will win the race? \nEnter a color (red, orange, yellow, green, blue, or purple): ")
        winner = turtleRace()
        if(userBet.lower() == winner.lower()):
            messagebox.showinfo(title="Result:", message=f"You Win! {userBet} won the race!")
        else:
            messagebox.showinfo(title="Result:", message=f"You Lose! {winner} won the race, not {userBet}!")
        
        cont = screen.textinput(title="Play again?", prompt="Do you want to play again? Type /'yes/' if so: ").lower() == "yes"

    
    screen.exitonclick()