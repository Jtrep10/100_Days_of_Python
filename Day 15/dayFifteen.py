#Coffee Machine Project

#Global supply amount
water = 300
milk = 200
coffee = 100
money = 0.0

def printReport():
    '''
    Prints out remaining resource amount
    '''
    print(f"Water: {water}ml")
    print(f"Milk: {milk}ml")
    print(f"Coffee: {coffee}g")
    print(f"Money: ${money}")
    
def checkMoney(price):
    global money
    numQuarters = int(input("How many quarters?: "))
    numDimes = int(input("How many dimes?: "))
    numNickels = int(input("How many nickels?: "))
    numPennies = int(input("How many pennies?: "))
    totalPay = round(0.25*numQuarters + 0.1*numDimes + 0.05*numNickels + 0.01*numPennies, 2)
    if(totalPay < price):
        return False
    elif(totalPay == price):
        money += totalPay
        return True
    else:
        money += price
        print(f"Here is ${(totalPay-price):.2f} in change.")
        return True
        

def makeEspresso():
    global water
    global coffee
    if(coffee < 18 and water < 50):
        print("Sorry, there isn't enough water or coffee.")
    elif(coffee < 18):
        print("Sorry, there isn't enough coffee.")
    elif(water < 50):
        print("Sorry, there isn't enough water.")
    elif(not checkMoney(1.50)):
        print("Sorry! That's not enough money for an espresso. Money refunded.")
    else:
        water -= 50
        coffee -= 18
        print("Here is your espresso. Enjoy!")

def makeLatte():
    global water
    global coffee
    global milk
    if(coffee < 24 and water < 200 and milk < 150):
        print("Sorry, there isn't enough water, milk, or coffee.")
    elif(coffee < 24 and water < 200):
        print("Sorry, there isn't enough coffee or water.")
    elif(coffee < 24 and milk < 150):
        print("Sorry, there isn't enough coffee or milk.")
    elif(water < 200 and milk < 150):
        print("Sorry, there isn't enough water or milk.")
    elif(coffee < 24):
        print("Sorry, there isn't enough coffee.")
    elif(water < 200):
        print("Sorry, there isn't enough water.")
    elif(milk < 150):
        print("Sorry, there isn't enough milk.")
    elif(not checkMoney(2.50)):
        print("Sorry! That's not enough money for a latte. Money refunded.")
    else:
        water -= 200
        coffee -= 24
        milk -= 150
        print("Here is your latte. Enjoy!")
        
def makeCappuccino():
    global water
    global coffee
    global milk
    if(coffee < 24 and water < 250 and milk < 100):
        print("Sorry, there isn't enough water, milk, or coffee.")
    elif(coffee < 24 and water < 250):
        print("Sorry, there isn't enough coffee or water.")
    elif(coffee < 24 and milk < 100):
        print("Sorry, there isn't enough coffee or milk.")
    elif(water < 250 and milk < 100):
        print("Sorry, there isn't enough water or milk.")
    elif(coffee < 24):
        print("Sorry, there isn't enough coffee.")
    elif(water < 250):
        print("Sorry, there isn't enough water.")
    elif(milk < 100):
        print("Sorry, there isn't enough milk.")
    elif(not checkMoney(3.00)):
        print("Sorry! That's not enough money for a cappuccino. Money refunded.")
    else:
        water -= 250
        coffee -= 24
        milk -= 100
        print("Here is your cappuccino. Enjoy!")
    

if __name__ == "__main__":
    isOn = True
    while(isOn):
        match input("What would you like? (espresso, latte, cappuccino?): ").lower():
            case "latte":
                makeLatte()
            case "cappuccino":
                makeCappuccino()
            case "espresso":
                makeEspresso()
            case "report":
                printReport()
            case "off":
                isOn = False
            case _:
                print("Incorrect input. Try again.")