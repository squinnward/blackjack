from dataclasses import dataclass
from enum import Enum
from time import sleep
import random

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

    @property
    def short_rank(self):
        if self == Rank.ACE:
            return "A"
        elif self == Rank.JACK:
            return "J"
        elif self == Rank.QUEEN:
            return "Q"
        elif self == Rank.KING:
            return "K"
        elif self == Rank.TEN:
            return "10"
        else:
            return str(self.value)


class Suit(Enum):
    HEARTS = 1
    DIAMONDS = 2
    SPADES = 3
    CLUBS = 4

    @property
    def short_suit(self):
        if self == Suit.HEARTS:
            return "♥"
        elif self == Suit.DIAMONDS:
            return "♦"
        elif self == Suit.SPADES:
            return "♠"
        elif self == Suit.CLUBS:
            return "♣"

@dataclass(frozen=True)
class Card:
    rank: Rank
    suit: Suit
    def name(self) -> str:
        return f"{self.rank.name.title()} of {self.suit.name.title()}"

    def short_name(self) -> str:
        return f"{self.rank.short_rank}{self.suit.short_suit}"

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
    def __init__(self, discord_id: int, player_name: str = "Player"):
        self.hand: list[Card] = []
        self.money: int = 100
        self.bet: int = 0
        self.activeDeck: Deck
        self.name = player_name
        self.discord_id: int | None = discord_id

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
                self.bet = player_bet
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

        
