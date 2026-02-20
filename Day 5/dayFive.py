import string
import random
# #Day 5 of 100 days of Python challenge
# letterCount = int(input("How many letters would you like in your password?\n"))
# symbolCount = int(input("How many symbols would you like?\n"))
# numberCount = int(input("How many numbers would you like?\n"))

# totalCount = letterCount + symbolCount + numberCount

# password = ""

# letters = list(string.ascii_lowercase)
# numbers = list((range(0,10)))
# symbols = list(r'$#@%!*')

# characterList = [letters, numbers, symbols]

# for i in range(totalCount):
#     charGroup = random.choice(characterList)
#     charChoice = random.choice(charGroup)
#     if(charGroup == numbers):
#         password += str(charChoice)
#         numberCount -= 1
#         if(numberCount <= 0):
#             characterList.remove(numbers)
#     if(charGroup == symbols):
#         password += charChoice
#         symbolCount -= 1
#         if(symbolCount <= 0):
#             characterList.remove(symbols)
#     if(charGroup == letters):
#         isCap = random.random()
#         if(isCap >= 0.5):
#             password += charChoice.upper()
#         else:
#             password += charChoice
#         letterCount -= 1
#         if(letterCount <= 0):
#             characterList.remove(letters)

# print(password)

letterCount = int(input("How many letters would you like in your password?\n"))
symbolCount = int(input("How many symbols would you like?\n"))
numberCount = int(input("How many numbers would you like?\n"))

letters = random.choices(list(string.ascii_letters), k=letterCount)
numbers = random.choices(list(string.digits), k=numberCount)
symbols = random.choices(list(r"$#@%!*"), k=symbolCount)

passwordBase = letters + numbers + symbols

random.shuffle(passwordBase)

print(''.join(passwordBase))

            
    
