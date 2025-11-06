import discord
from discord import app_commands
from discord.ext import commands
import requests, random, datetime
import config

class CrearPost(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="crearpost", description="📸 Crea un post con una imagen aleatoria del canal")
    @app_commands.guilds(discord.Object(id=config.GUILD_ID))
    async def crearpost(self, interaction: discord.Interaction):
        await interaction.response.defer()  # da tiempo a la API para responder

        try:
            # Llama a tu API local
            response = requests.get("http://localhost:8000/images")
            data = response.json()
            images = data.get("images", [])

            if not images:
                await interaction.followup.send("⚠️ No hay imágenes disponibles en la API aún.")
                return

            # Selecciona una imagen random
            image_url = random.choice(images)

            # Frases o copys aleatorios para acompañar la imagen
            frases = [
                "✨ ¡El arte del día! ¿Qué opinas?",
                "🔥 Publicación destacada del servidor 🐾",
                "💫 Simplemente increíble...",
                "🦊 ¡Mira esta joya!",
                "🎨 Inspiración visual directa del canal 💖",
                "🐾 Belleza furra del día 😺",
                "💥 ¡Post épico recién salido del horno!"
            ]
            frase = random.choice(frases)

            # Crea el embed tipo “post social”
            embed = discord.Embed(
                title="📸 Nuevo post del servidor",
                description=frase,
                color=discord.Color.random(),
                timestamp=datetime.datetime.utcnow()
            )
            embed.set_image(url=image_url)
            embed.set_footer(text=f"Publicado por {interaction.user.display_name}", icon_url=interaction.user.display_avatar.url)

            await interaction.followup.send(embed=embed)

        except Exception as e:
            await interaction.followup.send(f"❌ Error creando el post: {e}")

async def setup(bot):
    await bot.add_cog(CrearPost(bot))
