from game_logic import *
from blackjack import *

player = Player("Quinn")

game1 = Game(player)

game1.setup()
game1.play()


# game1.dealer.hand = [Card(Rank.EIGHT,Suit.HEARTS),Card(Rank.NINE,Suit.CLUBS)]
# game1.player.hand = [Card(Rank.JACK,Suit.HEARTS),Card(Rank.TEN,Suit.CLUBS)]
# game1.round_end()

# new game()

#     game.setup()

#     game.loop()

#     game.payout()

#     game.end()

# results.store()