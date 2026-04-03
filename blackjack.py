import random

def create_deck():
    suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    deck = [(rank, suit) for suit in suits for rank in ranks]
    random.shuffle(deck)
    return deck

def card_value(card):
    rank = card[0]
    if rank in ['J', 'Q', 'K']:
        return 10
    elif rank == 'A':
        return 11
    else:
        return int(rank)

def hand_value(hand):
    value = sum(card_value(card) for card in hand)
    aces = sum(1 for card in hand if card[0] == 'A')
    
    # Handle aces
    while value > 21 and aces:
        value -= 10
        aces -= 1
    
    return value

def display_hand(hand, hide_first=False):
    if hide_first:
        return f"[Hidden], {hand[1][0]} of {hand[1][1]}"
    return ', '.join([f"{card[0]} of {card[1]}" for card in hand])

def play_blackjack():
    deck = create_deck()
    
    # Deal initial cards
    player_hand = [deck.pop(), deck.pop()]
    dealer_hand = [deck.pop(), deck.pop()]
    
    print("Welcome to Blackjack!")
    print(f"Your hand: {display_hand(player_hand)} (Value: {hand_value(player_hand)})")
    print(f"Dealer's hand: {display_hand(dealer_hand, hide_first=True)}")
    
    # Player's turn
    while hand_value(player_hand) < 21:
        choice = input("Do you want to (h)it or (s)tand? ").lower()
        
        if choice == 'h':
            player_hand.append(deck.pop())
            print(f"Your hand: {display_hand(player_hand)} (Value: {hand_value(player_hand)})")
            
            if hand_value(player_hand) > 21:
                print("Bust! You lose.")
                return
        elif choice == 's':
            break
        else:
            print("Please enter 'h' for hit or 's' for stand.")
    
    # Dealer's turn
    print(f"\nDealer's hand: {display_hand(dealer_hand)} (Value: {hand_value(dealer_hand)})")
    
    while hand_value(dealer_hand) < 17:
        dealer_hand.append(deck.pop())
        print(f"Dealer hits: {display_hand(dealer_hand)} (Value: {hand_value(dealer_hand)})")
    
    # Determine winner
    player_value = hand_value(player_hand)
    dealer_value = hand_value(dealer_hand)
    
    print(f"\nFinal scores:")
    print(f"Your hand: {display_hand(player_hand)} (Value: {player_value})")
    print(f"Dealer's hand: {display_hand(dealer_hand)} (Value: {dealer_value})")
    
    if dealer_value > 21:
        print("Dealer busts! You win!")
    elif player_value > dealer_value:
        print("You win!")
    elif player_value < dealer_value:
        print("Dealer wins!")
    else:
        print("It's a tie!")

if __name__ == "__main__":
    while True:
        play_blackjack()
        play_again = input("\nDo you want to play again? (y/n): ").lower()
        if play_again != 'y':
            break
    print("Thanks for playing Blackjack!")