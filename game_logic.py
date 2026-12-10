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
        while self.roundover == False:
            self.dealer.show()
            self.player.show()
            
            if self.check_for_round_end():
                print("Round Over")
                self.round_end()
                self.roundover = True
                break

            while self.roundover == False:
                player_input = input("Hit or Stand?(H/S)")
                if player_input.lower().strip() == "h":
                    self.player.draw()
                    self.dealer.show()
                    self.player.show()
                    if self.check_for_round_end():
                        self.round_end()
                        self.roundover = True
                        break

                
                elif player_input.lower().strip() == "s":
                    while self.dealer.value() < 17 and self.roundover == False:
                        print("Dealer Draws...")
                        self.dealer.draw()
                        self.dealer.reveal()
                    self.round_end()
                    self.roundover = True
                    break


    def check_for_21(self):
        if any(x == 21 for x in [self.dealer.value(),self.player.value()]):
                    return True 

    def check_for_round_end(self) -> bool:
        if any(x >= 21 for x in [self.dealer.value(),self.player.value()]):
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

    def round_end(self):
        self.roundover = True
        self.dealer.reveal()
        self.player.show()

        if self.player.value() == self.dealer.value():
            print("Push, here's your bet back")

        elif self.dealer.value() == 21 and len(self.dealer.hand) == 2:
            print(f"Dealer wins, I'll be taking that ${self.player.bet}")

        elif self.player.value() == 21 and len(self.player.hand) == 2:
            print(f"BLACKJACK BABY")

        elif self.player.value() > 21:
            print("You've Busted")

        elif self.dealer.value() > 21:
            print("Dealer busted, you win!")

        elif self.dealer.value() > self.player.value():
            print("Dealer Wins!")

        elif self.player.value() > self.dealer.value():
            print("You win!") 


