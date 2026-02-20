import random

###Practice Exercise###
# friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
# print(friends[random.randint(0, len(friends)-1)])
# friendsNested = [["Alice"], ["Bob", "Charlie", "David", "Emanuel"]]
# print(friendsNested)

###Rock Paper Scissors Game###
rock = '''
 _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''
paper = '''
  _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
'''
scissors = '''
  _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
#Set up game
options = [rock, paper, scissors]
userNum = int(input("What do you choose? Type 0 for Rock, 1 for Paper, or 2 for Scissors.\n"))
if userNum not in [0, 1, 2]:
    print("Incorrect input, you lose!")
else:
    userChoice = options[userNum]
    gameNum = random.randint(0,2)
    gameChoice = options[gameNum]


    #Run game
    print(userChoice)
    print(f"Computer chose:\n{gameChoice}")
    if(userNum == gameNum):
        print("Tie!")
    elif(userNum == ((gameNum+1)%3)):
        print("You Win!")
    else:
        print("You Lose!")