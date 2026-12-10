from dataclasses import dataclass
from enum import Enum
from time import sleep
from blackjack import *
import random
import uuid

class Game():
    def __init__(self, player_obj):
        self.gameid: uuid = uuid.uuid4().hex
        self.player: Player = player_obj
        self.dealer: Dealer = Dealer()
        self.deck: Deck = Deck()
        self.roundover = False
        self.burnt_card: Card = None
        

    def setup(self):
        print("Excellent")
        print(f"Game ID:{self.gameid}")
        self.dealer.set_active_deck(self.deck)
        self.player.set_active_deck(self.deck)
        self.dealer.return_cards_to_deck()
        self.player.return_cards_to_deck()
        if self.burnt_card:
            self.deck.append(self.burnt_card)
            self.burnt_card = None

        print("Shuffling...")
        self.deck.shuffle()
        #Burn 1
        print("Burning a card...")
        self.burnt_card = self.deck.draw()
        print("OKAY!")
        # Collect bets
        print("How much you wanna bet?")
        self.player.get_player_bet()
        # Deal the cards 
        for _ in range(0 , 2):
            self.player.draw()
            self.dealer.draw()   

    
    def play(self):
        playerstood = False
        while self.roundover == False:
            self.dealer.show()
            self.player.show()
            
            if self.check_for_blackjack():
                print("Round Over, Blackjack!")
                self.payout()
                break

            if playerstood == False:
                player_input = input("Hit or Stand?(H/S)")
                if player_input.lower().strip() == "h":
                    self.player.draw()
                
                elif player_input.lower().strip() == "s":
                    playerstood = True
                    while self.dealer.value() < 17 and self.roundover == False:
                        self.dealer.reveal()
                        self.dealer.draw()
                        print("Dealer Draws...")
                        sleep(1)
                    


    
    def check_for_blackjack(self) -> bool:
        if self.player.value() == 21:
            if self.dealer.value() == 21:
                self.dealer.reveal()
                print("Push! Here's your bet back.")
                return True
                                
            else:
                self.dealer.reveal()
                print("BLACKJACK BABY LET'S GO!!")
                return True
            
        return False
                

    def check_for_bust(self) -> bool:
        if any(x > 21 for x in [self.dealer.value(),self.player.value()]):
            return True

    def get_higher_hand(self) -> Player | Dealer:
        if self.dealer.value() > self.player.value():
            return (self.dealer)
        else:
            return (self.player)

    def get_lower_hand(self) -> Player | Dealer:
        if self.dealer.value() < self.player.value():
            return (self.dealer)
        else:
            return (self.player)

    def check_win_or_push(self) ->  str:
        NotImplemented

    def payout(self) -> int:
        NotImplemented


player = Player("PLAYERSTRING")

game1 = Game(player)

game1.setup()
game1.play()