#Build Blackjack Game
'''
My Code
'''
import random
import os

cardList = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

def playGame():
    '''
    Determines if user wants to play game.
    Returns boolean value, False if no and True if yes.
    '''
    startGame = input("Do you want to play a game of Blackjack? Type \'y\' or \'n\': ").lower()
    if startGame == 'y':
        os.system('cls' if os.name == 'nt' else 'clear')
        return True
    elif (startGame == 'n'):
        return False
    else:
        print("Invalid input. Try again.")
        return playGame()
    
def hitPlayer(myHand, dealHand):
    gamePlay = input("Type \'y\' to get another card, type \'n\' to pass: ")
    if(gamePlay == 'y'):
        myHand.append(random.choice(cardList))
        myHand = checkForAce(myHand)
        bustOrBlackJack(myHand, dealHand)
    elif(gamePlay == 'n'):
        hitDealer(myHand, dealHand)
    else:
        print("Incorrect input. Try again.")
        hitPlayer(myHand, dealHand)
        
def checkForAce(hand):
    if(11 not in hand):
        return hand
    elif(sum(hand) > 21):
        while(11 in hand and sum(hand) > 21):
            elevenIndex = hand.index(11)
            hand[elevenIndex] = 1
        return hand
    else:
        return hand
        

def hitDealer(myHand, dealHand):
    while(sum(dealHand) <= 16):
        dealHand.append(random.choice(cardList))
        dealHand = checkForAce(dealHand)
    dealerTotal = sum(dealHand)
    playerTotal = sum(myHand)
    if(dealerTotal > 21):
        print(f"Your final hand: {myHand}, final score: {playerTotal}")
        print(f"Computer's final hand: {dealHand}, final score: {dealerTotal}")
        print("Computer went over! You Win!")
    elif(dealerTotal == 21):
        print(f"Your final hand: {myHand}, final score: {playerTotal}")
        print(f"Computer's final hand: {dealHand}, final score: {dealerTotal}")
        print("Computer got Blackjack! You Lose!")
    else:
        print(f"Your final hand: {myHand}, final score: {playerTotal}")
        print(f"Computer's final hand: {dealHand}, final score: {dealerTotal}")
        if(playerTotal > dealerTotal):
            print("You Win!")
        elif(playerTotal < dealerTotal):
            print("You Lose!")
        else:
            print("It's a Tie!")

def bustOrBlackJack(myHand, dealHand):
    '''
    Check if current hand is lost or blackjack
    
    :param hand: List[int]
    return string, total
    '''
    cardTotal = sum(myHand)
    if(cardTotal > 21):
        print(f"Your final hand: {myHand}, final score: {cardTotal}")
        print(f"Computer's final hand: {dealHand}, final score: {sum(dealHand)}")
        print("You went over. You Lose! :(")
    elif(cardTotal == 21):
        print(f"Your final hand: {myHand}, final score: {cardTotal}")
        print(f"Computer's final hand: {dealHand}, final score: {sum(dealHand)}")
        print("Blackjack! You Win! :)")
    else:
        print(f"Your cards: {myHand}, current score: {sum(myHand)}")
        print(f"Computer's first card: {dealHand[0]}")
        hitPlayer(myHand, dealHand)
        
def blackJack():
    '''
    Function that operates Blackjack game.
    Returns win or lose string depending on outcome.
    '''
    myHand = [random.choice(cardList), random.choice(cardList)]
    print(f"Your cards: {myHand}, current score: {sum(myHand)}")
    dealHand = [random.choice(cardList), random.choice(cardList)]
    print(f"Computer's first card: {dealHand[0]}")
    hitPlayer(myHand, dealHand)
    

if __name__ == "__main__":
    while(playGame()):
        blackJack()


    """
    Gemini Code
    """

# import random
# import os

# def clear_screen():
#     os.system('cls' if os.name == 'nt' else 'clear')

# def draw_card():
#     cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
#     return random.choice(cards)

# def calculate_score(hand):
#     """Calculates score and handles Ace conversion (11 to 1)."""
#     score = sum(hand)
#     # If bust and there's an Ace, convert 11 to 1 until score <= 21
#     while score > 21 and 11 in hand:
#         hand[hand.index(11)] = 1
#         score = sum(hand)
#     return score

# def compare(user_score, dealer_score):
#     if user_score > 21:
#         return "You went over. You lose 😤"
#     if dealer_score > 21:
#         return "Opponent went over. You win 😁"
#     if user_score == dealer_score:
#         return "Draw 🙃"
#     if dealer_score == 0: # Representing Natural Blackjack
#         return "Lose, opponent has Blackjack 😱"
#     if user_score == 0:
#         return "Win with a Blackjack 😎"
#     if user_score > dealer_score:
#         return "You win 😃"
#     else:
#         return "You lose 😤"

# def play_blackjack():
#     user_cards = [10, 11]
#     dealer_cards = [draw_card(), draw_card()]
#     game_over = False

#     while not game_over:
#         user_score = calculate_score(user_cards)
#         dealer_score = calculate_score(dealer_cards)
        
#         print(f"   Your cards: {user_cards}, current score: {user_score}")
#         print(f"   Computer's first card: {dealer_cards[0]}")

#         # Check for Natural Blackjack or Bust
#         if user_score == 21 or user_score > 21 or dealer_score == 21:
#             game_over = True
#         else:
#             user_should_deal = input("Type 'y' to get another card, 'n' to pass: ").lower()
#             if user_should_deal == "y":
#                 user_cards.append(draw_card())
#             else:
#                 game_over = True

#     # Dealer's turn (only if player hasn't busted)
#     while dealer_score != 0 and dealer_score < 17 and user_score <= 21:
#         dealer_cards.append(draw_card())
#         dealer_score = calculate_score(dealer_cards)

#     print(f"\n   Your final hand: {user_cards}, final score: {user_score}")
#     print(f"   Computer's final hand: {dealer_cards}, final score: {dealer_score}")
#     print(compare(user_score, dealer_score))

# if __name__ == "__main__":
#     while input("Do you want to play a game of Blackjack? 'y' or 'n': ").lower() == "y":
#         clear_screen()
#         play_blackjack()