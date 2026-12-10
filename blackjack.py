from dataclasses import dataclass
from enum import Enum
from time import sleep
from game_logic import *
import random


def main():
    deck1 = Deck()
    player1 = Player("player")
    dealer1 = Dealer()

    game_should_end = False

    while game_should_end == False:
        player_input = input(f"Care for a round of blackjack, {player1}? (Y/N)")

        if player_input.lower().strip() == "y":
            round_over = False
            game_setup(dealer1, player1, deck1)

# #################### GAME LOOP
            
            player_stood = False
            while round_over == False:
                # Show Hands, check win/bust
                dealer1.show()
                player1.show()
                
                #check blackjack
                if player1.value() == 21:
                    if dealer1.value() == 21:
                        dealer1.reveal()
                        print("Push! Here's your bet back.")
                        round_over = True
                        break
                    else:
                        dealer1.reveal()
                        print("BLACKJACK BABY LET'S GO!!")
                        round_over = True
                        break

                #Hit or Stand?
                if player_stood == False:
                    player_input = input("Hit or Stand?(H/S)")
                    if player_input.lower().strip() == "h":
                        player1.draw()
                    
                    elif player_input.lower().strip() == "s":
                        player_stood = True
                        while dealer1.value() < 17 and round_over == False:
                            dealer1.reveal()
                            dealer1.draw()
                            print("Dealer Draws...")
                            sleep(1)

                        if check_for_bust(dealer1, player1):
                            dealer1.reveal()
                            print(f"{get_higher_hand(dealer1, player1)} busted! {get_lower_hand(dealer1, player1)} Wins!")
                            round_over = True
                            break

                        if dealer1.value() > player1.value():
                            dealer1.reveal()
                            player1.show()
                            print("Dealer wins!")
                            round_over = True
                            break

                        else:
                            dealer1.reveal()
                            player1.show()
                            print(f"{player1} wins!")
                            round_over = True
                            break

                    
                if(check_for_bust(dealer1, player1)):
                    dealer1.reveal()
                    player1.show()
                    print(f"{get_higher_hand(dealer1, player1)} busted! {get_lower_hand(dealer1, player1)} Wins!")
                    round_over = True

                


# #################### GAME LOOP

        elif player_input.lower().strip() == "n":
            game_should_end = True

        else:
            print("Come again?")

    print("See you again!")
    


class Rank(Enum):
    ACE = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    JACK = 11
    QUEEN = 12
    KING = 13

    @property
    def blackjack_value(self):
        if self in (Rank.JACK, Rank.QUEEN, Rank.KING):
            return 10
        if self == Rank.ACE:
            return 11
        return int(self.value)

class Suit(Enum):
    HEARTS = 1
    DIAMONDS = 2
    SPADES = 3
    CLUBS = 4

@dataclass(frozen=True)
class Card:
    rank: Rank
    suit: Suit
    def name(self) -> str:
        return f"{self.rank.name.title()} of {self.suit.name.title()}"
    
    def value(self):
        return self.rank.blackjack_value
    
class Deck:
    def __init__(self):
        self.cards: list[Card] = []
        for rank in Rank:
            for suit in Suit:
                self.cards.append(Card(rank,suit))

    def show(self):
        for card in self.cards:
            print(card.name())

    def shuffle(self):
        random.shuffle(self.cards)

    def draw(self):
        return self.cards.pop()

    def append(self, card: Card):
        self.cards.append(card)
    
class Player:
    def __init__(self, name: str):
        self.hand: list[Card] = []
        self.money: int = 100
        self.bet: int = 0
        self.activeDeck: Deck
        self.name = name

    def __str__(self):
        return self.name

    def set_active_deck(self, deck):
        self.activeDeck = deck

    def draw(self):
        self.hand.append(self.activeDeck.draw())
    
    def get_player_bet(self) -> int:
        bet_gotten = False
        while bet_gotten == False:
            while True:
                try:
                    player_bet = int(input("$"))
                    break
                except ValueError:
                    print("In numerals, please")

            if player_bet > self.money:
                print(f"In your dreams. You only have ${self.money}")
            elif player_bet < 0:
                print(f"Nice Try.")
            elif player_bet == 0:
                print("Sure, we can do a friendly one.")
                bet_gotten = True

            elif player_bet <= self.money:
                self.money -= player_bet
                print(f"${player_bet} bet. you have ${self.money} left.")
                bet_gotten = True

    def value(self) -> int:
        return parse_hand(self.hand)
        
    def show(self):
        print(f"Your Hand: {", ".join(card.name() for card in self.hand)}, value:{self.value()}")

    def return_cards_to_deck(self):
        if len(self.hand) > 0:
            for card in self.hand:
                self.activeDeck.append(card)
            self.hand.clear()

class Dealer:
    def __init__(self):
        self.hand: list[Card] = []
        self.activeDeck: Deck

    def __str__(self):
        return "Dealer"
    
    def set_active_deck(self, deck) -> None:
        self.activeDeck = deck

    def draw(self) -> None:
        self.hand.append(self.activeDeck.draw())

    def show(self) -> None:
        print(f"Dealer is showing: {self.hand[0].name()}")

    def reveal(self):
        print(f"Dealer's Hand:{", ".join(card.name() for card in self.hand)}, value:{self.value()}")

    def value(self) -> int:
        return parse_hand(self.hand)
    
    def return_cards_to_deck(self):
        if len(self.hand) > 0:
            for card in self.hand:
                self.activeDeck.append(card)
            self.hand.clear()

def game_setup(dealer_obj: Dealer, player_obj: Player, deck_obj: Deck):
    print("Excellent")

    
    dealer_obj.set_active_deck(deck_obj)
    player_obj.set_active_deck(deck_obj)
    dealer_obj.return_cards_to_deck()
    player_obj.return_cards_to_deck()

    #Shuffle
    print("Shuffling...")
    deck_obj.shuffle()
    #Burn 1
    print("Burning a card...")
    burnt_card = deck_obj.draw()
    print("OKAY!")
    # Collect bets
    print("How much you wanna bet?")
    player_obj.get_player_bet()
    # Deal the cards 
    for _ in range(0 , 2):
        player_obj.draw()
        dealer_obj.draw()
    
def parse_hand(hand: list[Card]) -> int:

    hand_value: int = 0
    ace_counter = 0

    for card in hand:
        hand_value += card.value()
        if card.rank == Rank.ACE:
            ace_counter += 1

    if ace_counter == 2 and len(hand) == 2:
        return 21
    
    while hand_value > 21 and ace_counter > 0:
        hand_value -= 10
        ace_counter -= 1

    return hand_value

def check_for_bust(dealer_obj: Dealer, player_obj: Player) -> bool:
    if any(x > 21 for x in [dealer_obj.value(),player_obj.value()]):
        return True

def get_higher_hand(dealer_obj: Dealer, player_obj: Player) -> Player | Dealer:
    if dealer_obj.value() > player_obj.value():
        return (dealer_obj)
    else:
        return (player_obj)

def get_lower_hand(dealer_obj: Dealer, player_obj: Player) -> Player | Dealer:
    if dealer_obj.value() < player_obj.value():
        return (dealer_obj)
    else:
        return (player_obj)

def check_win_or_push(dealer_obj: Dealer, player_obj: Player) ->  str:
    NotImplemented
        
if __name__ == "__main__":
    main()