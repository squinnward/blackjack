import logging
import os
import discord
from dotenv import load_dotenv
from discord.ext import commands
import game_logic
import sql_helpers


load_dotenv()

class Bot(commands.Bot):
    user: discord.ClientUser

    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True

        super().__init__(command_prefix=commands.when_mentioned_or('pls '), intents=intents)

    async def on_ready(self):
        print(f'Logged in as {self.user} (ID: {self.user.id})')
        print('------')

class GameOverView(discord.ui.LayoutView):
    def __init__(self, game_state: game_logic.GameState):
        super().__init__(timeout=180)
        self.game_state = game_state
        self.status = discord.ui.TextDisplay(content=
            "## Round Over!\n" + f"{self.game_state.message}\n"
            f"Your bet ${self.game_state.player_bet:,}\n"
            f"Dealer's hand: {', '.join(f"`{card.short_name()}`" for card in self.game_state.dealer_hand)} "
            f"(Value: {self.game_state.dealer_value})\n"
            f"Your hand: {', '.join(f"`{card.short_name()}`" for card in self.game_state.player_hand)} "
            f"(Value: {self.game_state.player_value})\n"
            f"Your new balance:${int(sql_helpers.get_account_balance(self.game_state.player.discord_id)):,}"
        )
        
        if self.game_state.win == "y":
            accent_color = 0x009900
        elif self.game_state.win == "n":
            accent_color = 0xBC1140
        else:
            accent_color = 0x808080 

        self.add_item(
                    discord.ui.Container(
                        self.status,
                        accent_colour=accent_color
                    )                   
                )
        
class BlackjackView(discord.ui.LayoutView):
    def __init__(self, game: game_logic.Game, owner_id: str):
        super().__init__(timeout=180)
        self.owner_id = owner_id
        self.game = game
        self.state = self.game.get_game_state()

        # Display
        self.status = discord.ui.TextDisplay(content=
            "## BLACKJACK TIME\n"
            f"Your bet ${self.state.player_bet:,}\n"
            f"Dealer's Showing:`{self.state.dealer_hand[0].short_name()}`\n"
            f"Your hand: {', '.join(f"`{card.short_name()}`" for card in self.state.player_hand)} "
            f"(Value: {self.state.player_value})\n"
        )

        # Buttons
        hit_button = discord.ui.Button(
            style=discord.ButtonStyle.primary,
            label="HIT!",
            custom_id="btn_hit"
        )
        hit_button.callback = self.hit

        stand_button = discord.ui.Button(
            style=discord.ButtonStyle.primary,
            label="STAND!",
            custom_id="btn_stand"
        )
        stand_button.callback = self.stand

        # Layout
        self.add_item(
            discord.ui.Container(
                self.status,
                discord.ui.Separator(
                    visible=True,
                    spacing=discord.SeparatorSpacing.large
                ),
                discord.ui.ActionRow(hit_button, stand_button),
                accent_colour=0x5865f2
            )
        )

    async def hit(self, interaction: discord.Interaction):
        if self.interaction_check(interaction):
            self.state: game_logic.GameState = self.game.hit_player()
            self.status.content = (
                f"Your bet ${self.state.player_bet:,}\n"
                f"Dealer's Showing:`{self.state.dealer_hand[0].short_name()}`\n"
                f"Your hand: {', '.join(f"`{card.short_name()}`" for card in self.state.player_hand)} "
                f"(Value: {self.state.player_value})\n"
            )
            if self.state.roundover is True:
                await interaction.response.edit_message(view=GameOverView(self.state))
            
            await interaction.response.edit_message(view=self)

    async def stand(self, interaction: discord.Interaction):
        # print(f"self.owner_id:{self.owner_id} interaction.user.id:{interaction.user.id}")
        if self.interaction_check(interaction):
            self.state: game_logic.GameState = self.game.stand_player()
            
            if self.state.roundover is True:
                await interaction.response.edit_message(view=GameOverView(self.state))


    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if str(interaction.user.id) != str(self.owner_id):
            print("condition met")
            await interaction.response.send_message(
                "😡",
                ephemeral=True
            )
            return False
        return True

bot = Bot()



@bot.command()
async def blackjack(ctx: commands.Context, bet: str = ""):
    #Store Player ID and Name
    player_id = str(ctx.author.id)
    player_name = str(ctx.author.name)
    player_account = sql_helpers.get_account(player_id)
    if player_account is None:
        sql_helpers.create_account(player_id)
        player_account = sql_helpers.get_account(player_id)


    bet_verified = False    
    if bet_verified is False:
        while bet == "":
            def check(message: discord.Message):
                # Ensure the reply is from the same user in the same channel
                return message.author == ctx.author and message.channel == ctx.channel
            await ctx.send("How much you want to bet. (You can also say\"pls blackjack x\")", ephemeral=True)

            try:
                reply = await bot.wait_for("message", check=check, timeout=30.0)
                bet = reply.content
            except TimeoutError:
                await ctx.send("You took too long")
                return
        try:
            int(bet)
        except ValueError:
            await ctx.send("In numerals, please")
            return             
        if int(bet) > player_account.balance:
            await ctx.send(f"In your dreams. You only have ${player_account.balance:,}")
            return        
        elif int(bet) < 0:
            await ctx.send("Nice Try.")
            return
        elif int(bet) == 0:
            await ctx.send("Nah, you gotta have SOME skin in the game")
            return
        elif int(bet) <= player_account.balance:
            bet_verified = True

    #Start the game
    game_manager = game_logic.GameManager()
    game = game_manager.create_game(discord_id=player_id, player_name=player_name, player_bet=int(bet))
    bj_view = BlackjackView(game=game, owner_id=player_id)
    print(f"Player: {player_id}, Name: {player_name} starts a game of blackjack. UUID {game.gameid}")

    # Uncomment following line for test hand:
    # game.player.hand = [game_logic.Card(game_logic.Rank.ACE,game_logic.Suit.CLUBS),game_logic.Card(game_logic.Rank.ACE,game_logic.Suit.CLUBS)]
    #check for dealer natural 21
    if game.check_for_round_end() is True:
        game.round_end()
        await ctx.send(view=GameOverView(game.get_game_state()))
        return    

    
    await ctx.send(view=bj_view)


@bot.command()
async def balance(ctx: commands.Context):
    player_id = str(ctx.author.id)
    player_balance = sql_helpers.get_account_balance(player_id)
    await ctx.send(f"You have ${int(player_balance):,}")



bot.run(os.getenv('BOT_KEY'), log_level=logging.INFO)
