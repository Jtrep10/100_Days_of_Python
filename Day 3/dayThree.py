"""
Pizza Delivery If/Then tester
"""
# print("Welcome to Python Pizza Deliveries!")
# size = input("What size pizza do you want? S, M, or L: ")
# pepperoni = input("Do you want pepperoni on you pizza? Y or N: ")
# extraCheese = input("Do you want extra cheese? Y or N: ")

# total = 0
# if(size == "S"):
#     total = total + 15
#     if(pepperoni == "Y"):
#         total = total + 2
# elif(size == "M"):
#     total = total + 20
#     if(pepperoni == "Y"):
#         total = total + 3
# else:
#     total = total + 25
#     if(pepperoni == "Y"):
#         total = total + 3

# if(extraCheese == "Y"):
#     total = total + 1

# print(f"Total cost: ${total}")



"""
Choose your own adventure code
"""

gameOver = "Sorry, game over!"

print("Welcome to Treasure Island.\nYour mission is to find the treasure.\n You're at a cross road. Where do you want to go?")
direction = input("\tType \"left\" or \"right\"\n")
if(direction == "right"):
    print(gameOver)
else:
    swimmer = input("You've come to a lake. There is an island in the middle.\n\tType \"wait\" to wait for a boat. Type \"swim\" to swim across.")
    if(swimmer == "swim"):
        print(gameOver)
    else:
        color = input("You arrive at three doors of different colors.\n\tType either \"red\", \"yellow\", or \"blue\".")
        if color != "yellow":
            print(gameOver)
        else:
            print("You Win!")