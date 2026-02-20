#Day Eight Project
import string

alphabet = list(string.ascii_lowercase)

def encodeCeasar(word, shiftNum):
    word = word.lower()
    shifted = []
    for letter in word:
        if(letter not in alphabet):
            shifted.append(letter)
        else:
            letterIndex = alphabet.index(letter)
            newIndex = (letterIndex + shiftNum)%26
            shifted.append(alphabet[newIndex])
    encodedMessage = ''.join(shifted)
    print(f"Here's the encoded result: {encodedMessage}")

def decodeCeasar(word, shiftNum):
    word = word.lower()
    shifted = []
    for letter in word:
        if(letter not in alphabet):
            shifted.append(letter)
        else:
            letterIndex = alphabet.index(letter)
            newIndex = (letterIndex - shiftNum)
            shifted.append(alphabet[newIndex])
    decodedMessage = ''.join(shifted)
    print(f"Here's the encoded result: {decodedMessage}")

def goAgain():
    redo = input("Type \'yes\' if you want to go again. Otherwise type \'no\'\n")
    if(redo == 'yes'):
        return True
    elif(redo == "no"):
        return False
    else:
        print("Invalid input.")
        return goAgain()
    
if __name__ == "__main__":
    isRunning = True
    while(isRunning):
        setting = input("Type \'encode\' to encrypt. type \'decode\' to decrpt:\n")
        inputWord = input("Type your message:\n")
        inputShift = int(input("Type the shift number:\n"))
        if(setting == "encode"):
            encodeCeasar(inputWord, inputShift)
        elif(setting == "decode"):
            decodeCeasar(inputWord, inputShift)
        else:
            print("Invalid input setting. Please try again.")
            continue
        isRunning = goAgain()

# def calculate_love_score(name1, name2):
#     score = []
#     name1 = name1.lower()
#     name2 = name2.lower()
#     #True calculations
#     trueName1 = name1.count("t") + name1.count("r") + name1.count("u") + name1.count("e")
#     trueName2 = name2.count("t") + name2.count("r") + name2.count("u") + name2.count("e")
#     digitOne = trueName2 + trueName1
#     score.append(str(digitOne))
#     loveName1 = name1.count("l") + name1.count("o") + name1.count("v") + name1.count("e")
#     loveName2 = name2.count("l") + name2.count("o") + name2.count("v") + name2.count("e")
#     digitTwo = loveName2 + loveName1
#     score.append(str(digitTwo))
#     print(''.join(score))

# calculate_love_score("Angela Yu", "Jack Bauer")