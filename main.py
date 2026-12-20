import discord
from discord.ext import commands
from model import get_class

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./{attachment.filename}")
            label, confidence = get_class(model_path ="keras_model.h5",labels_path="labels.txt",image_path="./{attachment.filename")
            confidence_percent = round(confidence * 100)
            await ctx.send(f"bu fotoğraf bana {confidence_percent}% ihtimalle {label} gibi görünüyor")
    else:
        await ctx.send("gçrsel göndermeyi unuttun görsel yükle :()")

bot.run("")