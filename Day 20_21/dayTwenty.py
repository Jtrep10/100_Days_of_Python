#Snake.io Game
from turtle import Turtle, Screen
from random import randint
import time

class Snake:
    def __init__(self):
        #Build Turtles
        self.segments = []
        for i in range(3):
            self.score = 0
            turt = Turtle()
            turt.shape("square")
            turt.color("white")
            turt.up()
            turt.goto((0-(20*i)),0)
            turt.speed("fastest")
            self.segments.append(turt)
        self.head = self.segments[0]
    
    def moveSnake(self):
        for segNum in range(len(self.segments)-1, 0, -1):
            newX = self.segments[segNum-1].xcor()
            newY = self.segments[segNum-1].ycor()
            self.segments[segNum].goto(newX, newY)
        self.segments[0].fd(20)
    
    def growSnake(self):
        turt = Turtle()
        turt.ht()
        turt.shape("square")
        turt.color("white")
        turt.up()
        dir = self.segments[-1].heading()
        if(dir == 0):
            turt.goto(self.segments[-1].xcor()-20, self.segments[-1].ycor())
        elif(dir == 180):
            turt.goto(self.segments[-1].xcor()+20, self.segments[-1].ycor())
        elif(dir == 90):
            turt.goto(self.segments[-1].xcor(), self.segments[-1].ycor()-20) 
        else:
            turt.goto(self.segments[-1].xcor(), self.segments[-1].ycor()+20) 
        turt.st()
        turt.speed("fastest")
        self.segments.append(turt)
    
    def checkTurn(self, screen):
        screen.listen()
        screen.onkey(key="Up", fun=self.turnUp)
        screen.onkey(key="Down", fun=self.turnDown)
        screen.onkey(key="Right", fun=self.turnRight)
        screen.onkey(key="Left", fun=self.turnLeft)
    
    def turnUp(self):
        if(self.head.heading() != 270):
            self.head.seth(90)

    def turnLeft(self):
        if(self.head.heading() != 0):
            self.head.seth(180)
        
    def turnDown(self):
        if(self.head.heading() != 90):
            self.head.seth(270)
        
    def turnRight(self):
        if(self.head.heading() != 180):
            self.head.seth(0)
    
    def getHeadRange(self):
        xPos = self.head.xcor()
        yPos = self.head.ycor()
        xRange = (xPos - 20, xPos + 20)
        yRange = (yPos - 20, yPos + 20)
        return xRange, yRange
    
    def getBodyRange(self, turt):
        xPos = turt.xcor()
        yPos = turt.ycor()
        xRange = (xPos - 20, xPos + 20)
        yRange = (yPos - 20, yPos + 20)
        return xRange, yRange
    
    def checkCollision(self):
        headX, headY = self.getHeadRange()
        for i in range(1, len(self.segments)):
            bodyPos = self.segments[i].pos()
            if(self.head.distance(bodyPos) < 15):
                return True
        return False

class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.ht()
        self.up()
        self.color("blue")
        self.shape("circle")
        self.shapesize(0.5,0.5)
        self.speed("fastest")
        self.refresh()
        self.st()
    
    def destroy(self):
        self.ht()
    
    def refresh(self):
        self.goto(randint(-380, 380), randint(-280,260))
    
    def getRange(self):
        xPos = self.xcor()
        yPos = self.ycor()
        xRange = (xPos - 10, xPos + 10)
        yRange = (yPos - 10, yPos + 10)
        return xRange, yRange

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        
        self.up()
        self.color("white")
        self.goto(0, 270)
        self.ht()
    
    def updateScore(self, curScore, highScore):
        self.clear()
        self.write(f"Current Score = {curScore} | High Score = {highScore}", False, align="center", font=("Arial", 12, "normal"))
    
    def gameOver(self, score, highScore):
        self.clear()
        self.goto(0,0)
        self.write(f"Game Over!\nFinal Score = {score} | High Score = {highScore}", False, align="center", font=("Arial", 24, "normal"))

def inRange(snakeXRange, snakeYRange, objXRange, objYRange):
    for coord in objXRange:
        if(snakeXRange[0] > coord or coord > snakeXRange[1]):
            return False
    for coord in objYRange:
        if(snakeYRange[0] > coord or coord > snakeYRange[1]):
            return False  
    return True
        

if __name__ == "__main__":
    #create snake and set start settings
    snake = Snake()
    screen = Screen()
    food = Food()
    display = Scoreboard()
    display.updateScore(0,0)
    #create screen and set start settings
    screen.bgcolor("black")
    screen.setup(800,600)
    # print(screen.screensize())
    highScore = 0
    isPlaying = True
    while(isPlaying):
        screen.update()
        time.sleep(0.1)
        
        snake.moveSnake()
        snake.checkTurn(screen)
        
        snakeX, snakeY = snake.getHeadRange()
        foodX, foodY = food.getRange()
        
        if(inRange(snakeX, snakeY, foodX, foodY)):
            food.refresh()
            snake.growSnake()
            snake.score += 1
            display.updateScore(snake.score, highScore)
        if(snakeX[0] < -390 or snakeX[1] > 390 or snakeY[0] < -290 or snakeY[1] > 265):
            display.gameOver(snake.score, highScore)
            highScore = snake.score
            break
        if(snake.checkCollision()):
            display.gameOver(snake.score, highScore)
            highScore = snake.score
            break
            
    #exit on click
    screen.exitonclick()