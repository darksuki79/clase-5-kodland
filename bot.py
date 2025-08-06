import discord
from discord.ext import commands
import random
import os
import requests

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='¿', intents=intents)

def get_duck_image_url():
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

def get_dog_image_url():
    url = 'https://random.dog/woof.json'
    res = requests.get(url)
    data = res.json()
    return data['url']

def get_fox_image_url():
    url = 'https://randomfox.ca/floof/'
    res = requests.get(url)
    data = res.json()
    return data['image']

def get_pokemon_image(pokemon_name):
    url = f'https://pokeapi.co/api/v2/pokemon/{pokemon_name.lower()}'
    res = requests.get(url)
    if res.status_code != 200:
        return None
    data = res.json()
    return data['sprites']['front_default']

def get_anime_info(name):
    url = f'https://kitsu.io/api/edge/anime?filter[text]={name}'
    res = requests.get(url)
    data = res.json()
    if data['data']:
        anime = data['data'][0]
        title = anime['attributes']['canonicalTitle']
        synopsis = anime['attributes']['synopsis'][:500]  
        poster = anime['attributes']['posterImage']['original']
        return title, synopsis, poster
    return None

@bot.event
async def on_ready():
    print(f'Ha iniciado sesión como {bot.user}')

@bot.command('duck')
async def pato(ctx):
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def randon(ctx):
    imagenes = os.listdir('imagenes')
    img_name = random.choice(imagenes)
    with open(f'imagenes/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def perro(ctx):
    url = get_dog_image_url()
    await ctx.send(url)

@bot.command()
async def zorro(ctx):
    url = get_fox_image_url()
    await ctx.send(url)

@bot.command()
async def pokemon(ctx, nombre):
    url = get_pokemon_image(nombre)
    if url:
        await ctx.send(f'aqui esta el asombroso {nombre.capitalize()}:\n{url}')
    else:
        await ctx.send('checa q esa madre exista w, no la veo en mi base de datos')

@bot.command()
async def anime(ctx, *, nombre):
    info = get_anime_info(nombre)
    if info:
        title, synopsis, image = info
        await ctx.send(f"**{title}**\n{synopsis}\n{image}")
    else:
        await ctx.send('checa q esa madre exista w, no la veo en mi base de datos')

bot.run("")
