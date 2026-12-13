import discord
import os
import game_logic
from dotenv import load_dotenv
from discord.ext import commands
import logging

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




class BlackjackView(discord.ui.LayoutView):
    def __init__(self, game):
        super().__init__(timeout=180)

        self.game = game

        # Display
        self.status = discord.ui.TextDisplay(
            "# BLACKJACK TIME\n"
            "Here's your hand, and the dealer's hand."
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
        state = self.game.hit_player()

        self.status.content = "You hit! Here's your updated hand:\n" + \
            f"Your hand: {[card.short_name() for card in state.player_hand]} (Value: {state.player_value})\n"

        await interaction.response.edit_message(view=self)

    async def stand(self, interaction: discord.Interaction):
        #self.game.stand()

        self.status.content = "You stood!"

        await interaction.response.edit_message(view=self)


bot = Bot()

@bot.command()
async def blackjack(ctx: commands.Context):
    player_id = ctx.author.id
    player_name = ctx.author.name
    print(f"Player: {player_id}, Name: {player_name} starts a game of blackjack.")
    
    game = game_logic.Game(player_id=player_id, player_name=player_name)
    view = BlackjackView(game=game)
    await ctx.send(view=view)


bot.run(os.getenv('BOT_KEY'), log_level=logging.INFO)