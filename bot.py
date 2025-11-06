import discord
from discord.ext import commands
from discord import app_commands
import config
import os
import shutil
import threading
import asyncio

# 🧹 Borrar carpetas __pycache__ cada vez que inicia
for root, dirs, files in os.walk("."):
    for d in dirs:
        if d == "__pycache__":
            shutil.rmtree(os.path.join(root, d))

# ⚙️ Intents necesarios para leer mensajes e imágenes
intents = discord.Intents.default()
intents.message_content = True
intents.messages = True
intents.guilds = True

bot = commands.Bot(command_prefix=config.PREFIX, intents=intents)


# 🌐 --- Iniciar FastAPI en segundo plano ---
def start_fastapi():
    from fastapi_app import run_api  # se importa aquí para evitar conflictos
    run_api()


# 🎯 --- Evento on_ready ---
@bot.event
async def on_ready():
    print(f"\n✨ FurryBot conectado como {bot.user}")
    await bot.change_presence(activity=discord.Game("abrazando furros 🦊"))

    try:
        synced = await bot.tree.sync(guild=discord.Object(id=config.GUILD_ID))
        print(f"✅ {len(synced)} comandos sincronizados con el servidor.")
    except Exception as e:
        print(f"❌ Error al sincronizar: {e}")


# 🧩 --- Cargar todos los Cogs (incluyendo los en subcarpetas) ---
from pathlib import Path

async def load_cogs():
    base_path = Path("./cogs")
    for file in base_path.rglob("*.py"):
        if file.name.startswith("__"):
            continue
        # Convierte Path a formato de módulo importable
        module = ".".join(file.with_suffix("").parts)
        try:
            await bot.load_extension(module)
            print(f"✅ Cog cargado: {module}")
        except Exception as e:
            print(f"❌ Error cargando {module}: {e}")


# 🚀 --- Iniciar bot ---
async def main():
    # Iniciar FastAPI en hilo paralelo (no bloquea el bot)
    threading.Thread(target=start_fastapi, daemon=True).start()

    async with bot:
        await load_cogs()
        await bot.start(config.TOKEN)


# 🧠 --- Punto de entrada ---
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Bot detenido manualmente.")
