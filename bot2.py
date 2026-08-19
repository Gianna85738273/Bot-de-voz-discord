import discord  # Biblioteca para trabajar con la API de Discord
from discord.ext import commands  # Módulo para controlar el bot basado en comandos
import requests  # Biblioteca para hacer solicitudes HTTP
import pyttsx3  # Biblioteca para la síntesis de voz
from deep_translator import GoogleTranslator 
import asyncio

engine = pyttsx3.init()  # Crear un objeto para la síntesis de voz

#Crear el bot
intents = discord.Intents.default()  # Configurar los permisos para el bot
intents.message_content = True  # Habilitar la capacidad de leer el contenido de los mensajes
bot = commands.Bot(command_prefix="!", intents=intents)  # Crear un bot con el prefijo de comando especificado

@bot.command() 
async def start(ctx): #"ctx" contiene la información sobre quién y dónde se escribió el comando.
    await ctx.send("Hola, bienvenido") #espera a que Discord envíe el mensaje.

def datos_curiosos():
    base_url = "https://uselessfacts.jsph.pl/random.json"
    try:
        response = requests.get(base_url, timeout=10)
        response.raise_for_status() #comprueba que la API haya respondido correctamente.
        
        datos = response.json() #convierte el json en un diccionario
        texto_ingles = datos["text"] #busca el valor correspondiente a "text"
        texto_español = GoogleTranslator(
            source="en",
            target="es"
            ).translate(texto_ingles)
        return texto_español

    except requests.RequestException: #se ejecuta si hubo un problema con la solicitud
        return "No se pudo conectar con la API. Inténtalo más tarde."
    except (ValueError, KeyError):
        return "La API devolvió información con un formato inesperado."
    except Exception:
        return "Se obtuvo el dato, pero no pudo traducirse."

def reproducir_voz(texto: str):
    engine.say(texto)
    engine.runAndWait()
    
@bot.command()
async def speak(ctx):
    dato = datos_curiosos()
    await ctx.send(dato)
    reproducir_voz(dato)

bot.run("Tu TOKEN aquí")