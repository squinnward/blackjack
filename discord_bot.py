import discord
import os
from dotenv import load_dotenv
import logging

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$hello'):
        print(f'Hello message received from {message.author}\n{message.author.name}#{message.author.discriminator} ({message.author.id})')
        await message.channel.send('Hello!')

client.run(os.getenv('BOT_KEY'), log_level=logging.INFO)