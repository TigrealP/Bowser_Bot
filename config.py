from dotenv import load_dotenv
import os
from pathlib import Path

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

TOKEN = os.getenv("TOKEN")  # ya no “DISCORD_TOKEN”
PREFIX = os.getenv("PREFIX", "!")
