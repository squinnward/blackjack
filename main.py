from game_logic import *
from blackjack import *

player = Player("Quinn")

game1 = Game(player)

game1.setup()

def show_game_state(game: Game):
    state = game.get_game_state()
    print(f"Game ID: {state.game_id}")
    print(f"Player Hand: {[card.short_name() for card in state.player_hand]}")
    print(f"Player Value: {state.player_value}")
    print(f"Dealer Hand: {[card.short_name() for card in state.dealer_hand]}")
    print(f"Dealer Value: {state.dealer_value}")
    print(f"Round Over: {state.roundover}")
    print(f"Payout: {state.payout}")
    if state.win_or_lose:
        print(f"Winner: {state.win_or_lose.name}")
    else:
        print("Winner: None")

        
show_game_state(game1)

# game1.dealer.hand = [Card(Rank.EIGHT,Suit.HEARTS),Card(Rank.NINE,Suit.CLUBS)]
# game1.player.hand = [Card(Rank.JACK,Suit.HEARTS),Card(Rank.TEN,Suit.CLUBS)]
# game1.round_end()

# new game()

#     game.setup()

#     game.loop()

#     game.payout()

#     game.end()

# results.store()