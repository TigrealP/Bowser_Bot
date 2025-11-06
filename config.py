from dotenv import load_dotenv
import os
from pathlib import Path

# Cargar archivo .env desde la raíz del proyecto
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

# Variables de entorno
TOKEN = os.getenv("TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID", "0"))
PREFIX = os.getenv("PREFIX", "!")

print(f"[DEBUG] TOKEN loaded: {bool(TOKEN)}")  # <- Verifica si se cargó
