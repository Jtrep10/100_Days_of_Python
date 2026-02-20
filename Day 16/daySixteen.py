#OOP Project 1

from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

# def getPrice(drink):
#     lister = Menu()
#     for item in lister.menu:
#         if(item.name == drink):
#             return item.cost

if __name__ == "__main__":
    #print(getPrice("latte"))
    isOn = True
    menu = Menu()
    machine = CoffeeMaker()
    cashier = MoneyMachine()
    while isOn:
        order = input(f"What would you like? {menu.get_items()}: ")
        if(order == "off"):
            isOn = False
        elif(order == "report"):
            machine.report()
            cashier.report()
        else:
            drink = menu.find_drink(order)
            if(drink):
                if(machine.is_resource_sufficient(drink) and cashier.make_payment(drink.cost)):
                    machine.make_coffee(drink)
                