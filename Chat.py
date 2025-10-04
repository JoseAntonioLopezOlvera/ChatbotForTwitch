import os

# Forzar uso de GPU para Ollama
os.environ["OLLAMA_USE_GPU"] = "1"

from twitchAPI.chat import Chat, EventData, ChatMessage, ChatSub, ChatCommand
from twitchAPI.type import AuthScope, ChatEvent
from twitchAPI.oauth import UserAuthenticator
from twitchAPI.twitch import Twitch

import asyncio
import requests
import random

APP_ID = "COLOCAR EL APP ID GENERADO POR EL ARCHIVO GetOauth.py" 
APP_SECRET = "COLOCAR EL SECRET KEY GENERADO POR EL ARCHIVO GetOauth.py"

USER_SCOPE = [AuthScope.CHAT_READ, AuthScope.CHAT_EDIT]
TARGET = "COLOCAR EL CANAL DE TWITCH AL QUE SE DESEA CONECTAR"

async def on_message(msg: ChatMessage):
    print(f'{msg.user.display_name} - {msg.text}')

    if msg.text.lower().strip() == "hi":
        saludos = [
            f"¡Hey @{msg.user.display_name}! 😄 Hola hola.",
            f"¡Wena @{msg.user.display_name}! 🦀",
            f"¡Ey @{msg.user.display_name}! 👋 ¿Cómo estás?",
            f"¡Hola @{msg.user.display_name}! 🙌 Bienvenido al stream."
        ]
        await msg.chat.send_message(msg.room.name, random.choice(saludos))


async def on_ready(ready_event: EventData):
    await ready_event.chat.join_room(TARGET)
    print("bot listo")

async def javier(cmd: ChatCommand):
    await cmd.reply("Hi javi")

async def kami(cmd: ChatCommand):
    await cmd.reply("Hi Kami ")
"""
async def Hi_command(cmd: ChatCommand):
    
    if "hi" in msg.text.lower()

    saludos = [
        "¡Hola! 😄",
        "¡Buenas! 👋",
        "¡Qué tal! 🙌",
        "¡Ey! 👀",
        "¡Wena wena! 🦀"
    ]
    await cmd.reply(random.choice(saludos))
"""
async def chatcito_command(cmd: ChatCommand):
    prefix = "!" + cmd.name + " "
    if cmd.text.startswith(prefix):
        args = cmd.text[len(prefix):]
    else:
        args = ""
    
    if args:
        prompt = args
    else:
        await cmd.reply("No escribiste nada después del comando.")
        return

    url = "http://localhost:11434/v1/chat/completions" #Cambiar URL por OLLAMA instalado en PC
    headers = {"Content-Type": "application/json"}

    system_prompt = (
        "Eres un asistente que responde en español, de forma clara y concisa. "
        "Prioriza la respuesta más corta posible."
    )

    data = {
        "model": "gemma3:27b",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 100,
        "temperature": 0.5
    }

    response = requests.post(url, json=data, headers=headers)
    response.raise_for_status()
    respuesta = response.json()
    await cmd.reply(respuesta['choices'][0]['message']['content'])

async def run_bot():
    bot = await Twitch(APP_ID, APP_SECRET)
    token = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" #Token generado por el archivo GetOauth.py
    refresh_token = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" #Refresh token generado por el archivo GetOauth.py
    await bot.set_user_authentication(token, USER_SCOPE, refresh_token)

    chat = await Chat(bot)
    chat.register_event(ChatEvent.READY, on_ready)
    chat.register_event(ChatEvent.MESSAGE, on_message)
    #chat.register_command('hihi', Hi_command)
    chat.register_command('chat', chatcito_command)
    chat.register_command('javier', javier)
    chat.register_command('kami', kami)
    
    chat.start()
    try:
        input('press ENTER to stop \n')
    finally:
        chat.stop()
        await bot.close()

if __name__ == "__main__":
    asyncio.run(run_bot())





























