from blackjack import *
import random
import uuid
import sql_helpers
from datetime import datetime
from dataclasses import dataclass




@dataclass
class GameState:
    game_id: uuid
    player: Player
    player_hand: tuple
    player_value: int
    dealer_hand: tuple
    dealer_value: int
    deck: Deck
    roundover: bool
    payout: int
    message: str
    win: str
    player_bet: int
    

class Game():
    def __init__(self, player_id: int, player_name: str = "Player"):
        self.gameid: uuid = uuid.uuid4().hex
        self.player: Player = Player(discord_id=player_id, player_name=player_name)
        self.dealer: Dealer = Dealer()
        self.deck: Deck = Deck()
        self.player.set_active_deck(self.deck)
        self.dealer.set_active_deck(self.deck)
        self.roundover = False
        self.burnt_card: Card = None
        self.win: bool = False
        self.message: str = "you shouldn't be seeing this"
        self.player_bet: int = 0
        

    def setup(self):
        self.deck.shuffle()
        for _ in range (0, 2):
            self.dealer.draw()
            self.player.draw()

    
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
                    self.stand_player()
                    break

    def get_game_state(self) -> GameState:
        return GameState(
            game_id=self.gameid,
            player=self.player,
            player_hand=tuple(self.player.hand),
            player_value=self.player.value(),
            dealer_hand=tuple(self.dealer.hand),
            dealer_value=self.dealer.value(),
            deck=self.deck,
            roundover=self.roundover,
            payout=0,
            win=self.win,
            message=self.message,
            player_bet=self.player_bet
        )

    def stand_player(self)  -> GameState:
        while self.dealer.value() <= 17:
            self.dealer.draw()
        
        self.round_end()
        return self.get_game_state()
    
    def hit_player(self) -> GameState:
        self.player.draw()
        if self.check_for_round_end():
            self.round_end()
        return self.get_game_state()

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

        if self.player.value() == self.dealer.value():
            self.message = "Push, here's your bet back"
            self.win = "p"
            

        elif self.dealer.value() == 21 and len(self.dealer.hand) == 2:
            self.message = (f"Tough luck, hate to see it. You lose ${self.player_bet:,}")
            self.payout = self.player_bet * -1
            self.win = "n"
            

        elif self.player.value() == 21 and len(self.player.hand) == 2:
            self.message = (f"BLACKJACK BABY!! You win ${int(self.player_bet * 1.5):,}")
            self.payout = int(self.player_bet * 1.5)
            self.win = "y"
            

        elif self.player.value() > 21:
            self.message = (f"You've Busted, I'll be taking that ${self.player_bet:,}")
            self.payout = self.player_bet * -1
            self.win = "n"

        elif self.dealer.value() > 21:
            self.message = (f"Dealer busted, you win! Winnings: ${self.player_bet:,}")
            self.payout = self.player_bet
            self.win = "y"

        elif self.dealer.value() > self.player.value():
            self.message = (f"Dealer Wins! I'll be taking that ${self.player_bet:,}")
            self.payout = self.player_bet * -1
            self.win = "n"

        elif self.player.value() > self.dealer.value():
            self.payout = self.player_bet
            self.message = (f"You win! Winnings: ${self.payout:,}") 
            self.win = "y"

        
        self.log_game_state()



    def log_game_state(self) -> None:
        game_end_state = self.get_game_state()
        finished_game_obj: sql_helpers.FinishedGame = sql_helpers.FinishedGame(
            game_end_state.game_id,
            game_end_state.player.discord_id,
            game_end_state.player_bet,
            self.win,
            self.payout,
            datetime.now()
        )
        sql_helpers.update_account_balance(discord_id=self.player.discord_id, amount=(int(self.payout)))
        sql_helpers.log_game(finished_game_obj)

class GameManager:
    def __init__(self):
        self.games: dict[str, Game] = {}

    def create_game(self, discord_id: int, player_name: str, player_bet: int) -> Game:
        game = Game(discord_id, player_name)
        game.player_bet = player_bet

        game.setup()

        self.games[game.gameid] = game
        return game

    def get_game(self, game_id: str) -> Game | None:
        return self.games.get(game_id)