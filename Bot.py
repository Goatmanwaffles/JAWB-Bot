import discord # type: ignore
import os
from dotenv import load_dotenv # type: ignore
from mtgsdk import Card
from mtgsdk import Set
from mtgsdk import Type
from mtgsdk import Supertype
from mtgsdk import Subtype
from mtgsdk import Changelog
from pathlib import Path
import requests
import json
import zipfile
import random


load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

#MTG CARD LOADING
mtgCardInfo = Path("./MTG/AllPrintings.json")
if not mtgCardInfo.is_file():
    print("Attempting to Fetch MTG Card Data")
    response = requests.get("https://mtgjson.com/api/v5/AllPrintings.json.zip")
    if response:
        with open("./MTG/AllPrintings.json.zip", 'wb') as mtgCardsZip:
            mtgCardsZip.write(response.content)
        with zipfile.ZipFile('./MTG/AllPrintings.json.zip', 'r') as data:
            cardData = data.extractall("./MTG")
        print("finished reading")
    else:
        print("Failed to Fetch MTG Card Data")

with open("./MTG/AllPrintings.json", "rb") as cardFile:
    raw = json.load(cardFile)["data"]
CARD_INDEX = {}
for set_data in raw.values():
    for card in set_data["cards"]:
        name = card["name"].lower()
        if name not in CARD_INDEX:
            CARD_INDEX[name] = card

@client.event
async def on_ready():
    print(f'Logged in as {client.user}')
    

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    
    if message.content.startswith('$Juan' or '$juan'):
        with open("./imgs/Juan.webp", "rb") as juan:
            print("Img Found")
            picture = discord.File(juan)
            await message.channel.send(file=picture)

    if message.content.lower() == "$help":
        await message.channel.send("""
# Welcome to JAWB Bot 
(Just Another Weird Bot) made by Logan!
# Commands
$help - Displays this help message
$Juan - Shows Juan...
$magic [CARDNAME] - Find a Magic the Gathering Card
       random     - Find a random Magic Card
""")
    
    if message.content.startswith("$magic"):
        cardName = message.content[7:]
        print(cardName)
        if cardName != "":
            #print(CARD_INDEX)
            if cardName == "random":
                random_key = random.choice(list(CARD_INDEX.keys()))
                card = CARD_INDEX.get(random_key)
            else:
                card = CARD_INDEX.get(cardName.lower())
            if card:
                print(card["text"])
                fileFace = "front"
                fileType = "large"
                fileFormat = "jpg"
                SCRY_CODE = card["identifiers"]["scryfallId"]
                dir1 = SCRY_CODE[0]
                dir2 = SCRY_CODE[1]
                IMG_URL = f"https://cards.scryfall.io/{fileType}/{fileFace}/{dir1}/{dir2}/{SCRY_CODE}.{fileFormat}"
                await message.channel.send(IMG_URL)
            else:
                await message.channel.send("Could not find card. Sorry!")


client.run(os.getenv('BOT_KEY'))