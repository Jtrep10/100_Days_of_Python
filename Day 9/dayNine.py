import os

def addBidder(curDict):
    bidName = input("What is your name? ")
    if bidName in curDict.keys():
        bidName = input("Name already entered in auction. " +
                        "if you're upping your bid, retype your name," +
                        " otherwise enter a psuedonym or different name.\n")
    bidAmount = int(input("What is your bid amount? $"))
    curDict[bidName] = bidAmount
    return curDict
    
def checkEnd():
    inp = input("Are there any new bidders? Type \'yes\' or \'no\'.\n")
    return (inp.lower() == "yes")

# def findWinner(dict):
#     """
#     My Code
#     """
#     maxVal = -1
#     winName = ""
#     for key, val in dict.items():
#         if(val > maxVal):
#             maxVal = val
#             winName = key
#     if(maxVal == -1):
#         print("No valid bids entered.")
#     else:
#         print(f"The winner is {winName} with bid of ${maxVal}")

def findWinner(dict):
    """
    Optimized Code
    
    """
    if not dict:
        print("No valid bids entered.")
    else:
        winName = max(dict, key=dict.get)
        maxVal = dict[winName]
        print(f"The winner is {winName} with bid of ${maxVal}")
            

if __name__ == "__main__":
    bidList = {}
    isBidding = True
    while(isBidding):
        os.system('clear')
        bidList = addBidder(bidList)
        isBidding = checkEnd()
    os.system('clear')
    findWinner(bidList)