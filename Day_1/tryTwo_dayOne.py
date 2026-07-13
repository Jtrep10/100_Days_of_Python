if __name__ == "__main__":
    print("Welcome to the Band Name Generator.")
    stillGenerating = True
    while(stillGenerating):
        try:
            cityName:str = input("What's the name of the city you grew up in?\n")
            petName:str = input("What's your pet's name?\n")
            print(f"Your band name could be {cityName} {petName}")
            stillGenerating = (input("Do you want another band name (y/n)?\n").upper() == "Y")
        except Exception as e:
            print("Improper input detected. Try again.")
            
    
