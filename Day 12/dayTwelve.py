#Number guessing game
import random
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def numberGuesser(difLevel, randNum):
    '''
    Function to operate the main guessing game and
    check if input is valid.
    
    :param difLevel: string
    '''
    if(difLevel == "easy"):
        numChances = 10
    elif(difLevel == "hard"):
        numChances = 5
    else:
        print("Improper Input. Game Over!")
        return False
    while(numChances > 0):
        try:
            userIn = int(input("Enter Your Guess: "))
            if(userIn == randNum):
                print(f"Congratulations! The number was: {randNum}")
                return None
            elif(userIn > randNum):
                numChances -= 1
                print(f"Too high.\nGuess again.\nYou have {numChances} attempts remaining to guess the number.")
            elif(userIn < randNum):
               numChances -= 1
               print(f"Too low.\nGuess again.\nYou have {numChances} attempts remaining to guess the number.") 
        except Exception as E:
            print(f"{E}\nTry Again")
    print(f"You Lose! The answer was: {randNum}")
    return None

def playAgain():
    return (input("Would you like to play again? Type \'yes\' if so. ").lower() == "yes")
        

if __name__ == "__main__":
    isPlaying = True
    while(isPlaying):
        print("Welcome to the Number Guessing Game!\nI'm thinking of a number between 1 and 100.")
        difLevel = input("Choose a difficulty level. Type \'easy\' or \'hard\': ").lower()
        randNum = random.randint(1,100)
        numberGuesser(difLevel, randNum)
        isPlaying = playAgain()
        clear_screen()