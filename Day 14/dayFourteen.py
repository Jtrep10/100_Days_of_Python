#Higher/Lower Game
import random
import os
from gameData import data

vowelList = ['a', 'e', 'i', 'o', 'u']

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
    
def getRandomAccount(n = -1):
    if(n==-1):
        return data[random.randint(0,len(data)-1)]
    else:
        z = data[random.randint(0,len(data)-1)]
        while(z==n):
          z = data[random.randint(0,len(data)-1)]  
        return z
    
def buildProfessionString(profile):
    if(profile['description'][0].lower() in vowelList):
        return "an " + profile['description']
    else:
        return "a " + profile['description']
    
def findWinner(dictA, dictB):
    return dictA['follower_count'] >= dictB['follower_count']
    
def runGame():
    isCorrect = True
    score = 0
    dictA = getRandomAccount()
    while(isCorrect):
        print(f"Compare A: {dictA['name']}, {buildProfessionString(dictA)}, from {dictA['country']}.")
        print("VS.")
        dictB = getRandomAccount(dictA)
        print(f"Against B: {dictB['name']}, {buildProfessionString(dictB)}, from {dictB['country']}.")
        isALarger = findWinner(dictA, dictB)
        answer = input("Who has more followers? Type \'A\' or \'B\': ").lower()
        if(answer == "a"):
            if(isALarger):
                score += 1
            else:
                isCorrect = False
        elif(answer =="b"):
            if not isALarger:
                score += 1
            else:
                isCorrect = False
        else:
            print("Incorrect input. You Lose")
        clear_screen()
        dictA = dictB
        if(isCorrect):
            print(f"Good Job! Current Score: {score}")
        else:
            print(f"You lose. Final score was: {score}")
        


if __name__ == "__main__":
    runGame()