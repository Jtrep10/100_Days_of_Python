#Calulator Application
import operator
import os

ops = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}

def miniCalc(val1, val2, opera):
    """
    Summary:
        Performs basic calculation operations
        between two floats

    Args:
        val1 (float): first number in calculation
        val2 (float): second number in calculation
        opera (str): operator for calculation

    Returns:
        float: result of calculation
    """
    return ops[opera](val1, val2)

if __name__ == "__main__":
    usePast = False
    pastAns = 0
    while(True):
        if(usePast):
            num1 = pastAns
        else:
            os.system('clear')
            num1 = float(input("What's the first number? "))
        opera = input("+\n-\n*\n/\nPick an operation: ")
        num2 = float(input("What's the next number?: "))
        try:
            pastAns = miniCalc(num1, num2, opera)
            print(str(num1) + " " + opera + " " + str(num2) + " = " + str(pastAns))
            usePast = (input(f"Type \'y\' to continue calculating with {pastAns}. Type anything else to start new calculation: ").lower() == 'y')
        except Exception as e:
            print(e)
            print("Invalid inputs. Try again.")