import discord
from dotenv import load_dotenv
import os
load_dotenv()

client=discord.Client(intents=discord.intents.difault())

@client.event
async def on_ready():
    print("bot online") 

client.run(os.getenv("TOKEN"))




    