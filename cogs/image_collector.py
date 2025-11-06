import discord
from discord.ext import commands
import os, json

DATA_FILE = "images.json"

# 🧩 Funciones de persistencia -----------------------------
def load_images():
    """Carga la lista de imágenes desde el archivo JSON."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data.get("images", [])
        except Exception as e:
            print(f"⚠️ Error cargando {DATA_FILE}: {e}")
            return []
    return []

def save_images(image_list):
    """Guarda la lista de imágenes en el archivo JSON."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump({"images": image_list}, f, indent=4, ensure_ascii=False)

# 🐾 Cog principal -----------------------------------------
class ImageCollector(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.channel_id = 1434957492378533898  # 👈 canal configurado
        self.image_links = load_images()
        print(f"📂 {len(self.image_links)} imágenes cargadas desde {DATA_FILE}")

    @commands.Cog.listener()
    async def on_ready(self):
        """Escanea el historial del canal para cargar imágenes antiguas."""
        await self.bot.wait_until_ready()
        channel = self.bot.get_channel(self.channel_id)
        if not channel:
            print("❌ No se encontró el canal. Revisa el ID o permisos.")
            return

        print(f"🔍 Escaneando canal: #{channel.name} ({channel.id})...")

        async for message in channel.history(limit=None):
            if message.attachments:
                for attachment in message.attachments:
                    if attachment.content_type and "image" in attachment.content_type:
                        if attachment.url not in self.image_links:
                            self.image_links.append(attachment.url)
                            print(f"🖼️ Imagen agregada: {attachment.url}")

        save_images(self.image_links)
        print(f"✅ Escaneo completo. Total guardadas: {len(self.image_links)}")

    @commands.Cog.listener()
    async def on_message(self, message):
        """Detecta imágenes nuevas enviadas en el canal."""
        if message.channel.id != self.channel_id:
            return

        if message.attachments:
            for attachment in message.attachments:
                if attachment.content_type and "image" in attachment.content_type:
                    if attachment.url not in self.image_links:
                        self.image_links.append(attachment.url)
                        save_images(self.image_links)
                        print(f"🆕 Nueva imagen guardada: {attachment.url}")

async def setup(bot):
    await bot.add_cog(ImageCollector(bot))
