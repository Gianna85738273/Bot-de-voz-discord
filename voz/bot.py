import discord  # Biblioteca para trabajar con la API de Discord
from discord.ext import commands  # Módulo para controlar el bot basado en comandos
import requests  # Biblioteca para hacer solicitudes HTTP
import pyttsx3  # Biblioteca para la síntesis de voz

engine = pyttsx3.init()  # Crear un objeto para la síntesis de voz

# Inicializar el objeto del bot
intents = discord.Intents.default()  # Configurar los permisos para el bot
intents.message_content = True  # Habilitar la capacidad de leer el contenido de los mensajes
bot = commands.Bot(command_prefix="!", intents=intents)  # Crear un bot con el prefijo de comando especificado

def get_fact(city: str) -> str:
    base_url = f"https://wttr.in/{city}?format=%C+%t"
    response = requests.get(base_url)

    if response.status_code == 200:
        return response.text.strip()
    else:
        return "No se pudo obtener la información del clima. Por favor, inténtalo más tarde."

def speak(text: str):
    """
    Convierte el texto en voz usando pyttsx3.

    Parámetros: 
        texto(str): texto a vocalizar.
    """
    engine.say(text)
    engine.runAndWait()

@bot.command()
async def weather(ctx, *, city:str):
    weather_info = get_fact(city)
    await ctx.send(f"Clima en {city}: {weather}")
    speak(weather_info)

bot.run("Pon tu TOKEN aquí")