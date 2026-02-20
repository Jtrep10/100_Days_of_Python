#Hangman Game
import requests
import random
import string

#Get words
wordSite = "https://www.mit.edu/~ecprice/wordlist.10000"
response = requests.get(wordSite)
wordList = response.text.splitlines()

HANGMANPICS = ['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']

titleScreen = '''

'''
#Checks if input word is complete
def checkVictory(word):
    if "_" in word:
        return False
    else:
        return True

#Variable determining if User Lost
isHanged = False

#Method to find if and where the guessed letter is
#In chosen word
def findAndReplace(letter, word, psuedo):
    for i in range(len(word)):
        if(word[i] == letter):
            psuedo[i] = letter
    return psuedo
            
#Generate blank word
def generatePseudo(amount):
    psuedo = []
    for i in range(amount):
        psuedo.append("_")
    return psuedo

#Print psuedo word
def printPsuedo(psuedo):
    ans = ""
    for i in range(len(psuedo)-1):
        ans = ans + psuedo[i] + " "
    ans = ans + psuedo[len(psuedo)-1]
    return ans

#Method that starts and repeats game
def startGame():
    lives = 0
    chosenWord = random.choice(wordList)
    #print(chosenWord)
    psuedo = generatePseudo(len(chosenWord))
    print(printPsuedo(psuedo))
    possibleChoices = list(string.ascii_lowercase)
    guessed = []
    while(not checkVictory(psuedo)):
        #Print ascii display
        print(HANGMANPICS[lives])
        #Get users' guess and add to lists
        print(f"Letters guessed: {guessed}\nLetters not guessed: {possibleChoices}")
        guess = input("\nGuess a Letter: ")
        if(guess not in list(string.ascii_letters)):
            print("Invalid input")
            continue
        guess = guess.lower()
        #Check guess
        if(guess in guessed):
            print("\nAlready Guessed!")
            print(f"Lives Remaining: {6-lives}")
        elif(guess not in chosenWord):
            print("\nIncorrect Guess!")
            lives += 1
            print(printPsuedo(psuedo))
            print(f"Lives Remaining: {6-lives}")
            if(lives >= 6):
                print(HANGMANPICS[lives])
                return(f"You Lose! Answer: {chosenWord}")
        else:
            updatedPsuedo = findAndReplace(guess, chosenWord, psuedo)
            psuedo = updatedPsuedo
            print(printPsuedo(updatedPsuedo))
            print(f"Lives Remaining: {6-lives}")
        possibleChoices.remove(guess)
        guessed.append(guess)
    return("You Win!")

#Main Method
if __name__ == "__main__":
    playAgain = True
    while(playAgain):
        print(startGame())
        ask = input("Do you want to play again? Type yes or no.\n")
        if(ask.lower() != "yes"):
            playAgain = False