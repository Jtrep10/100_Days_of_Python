#Welcome message
print("Welcome to the tip calculator!")
#get meal cost
bill = float(input("What was the total bill? $"))
#get tip percentage
tip = int(input("How much tip would you like to give? 10, 12, or 15? "))
#get number of diners
diners = int(input("How many people to split the bill?"))
#Calculate total
total = (bill + (bill * (tip/100)))/diners
total = round(total, 2)
#Output statement
print(f"Each person should pay: ${total}")