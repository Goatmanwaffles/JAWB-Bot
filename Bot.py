import discord
import os
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    
    if message.content.startswith('$Juan' or '$juan'):
        with open("./imgs/juan.webp", "rb") as juan:
            print("Img Found")
            picture = discord.File(juan)
            await message.channel.send(file=picture)

    if message.content.toLower() == "$help":
        await message.channel.send("""
            # Welcome to JAWB Bot 
            (Just Another Weird Bot) made by Logan!
            #Commands
            $help - Displays this help message
            $Juan - Shows Juan...
""")


client.run(os.getenv("BOT_KEY"))