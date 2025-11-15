import discord
from discord.ext import commands
from discord import app_commands
import random
import requests


class PoemaBonito(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

        self.poemas = [
            "Eres lo más lindo que alguna vez le ha podido pasar al león programador que creó este bot, por favor, jamás lo dejes solito 🦁✨",
            "Eres la estrella que ilumina el cielo oscuro de mi mundo, la cual siempre me encanta ver y apreciar su belleza🌙💕",
            "No le hagas caso al león cascarrabias que habita en mi, sabes muy bien que eres lo que más quiero en el mundo 🐯🌸",
            "Quisiera que fueras el sol que calienta mis mañanas frías, con tus lindos abrazos y tus suaves caricias🧡",
            "Ojalá poder guardar tus besos por siempre para jamás dejar de sentir tan bello sentimiento 🔮🌷",
        ]

    @app_commands.command(
        name="poema",
        description="Genera un poema lindo dedicado a alguien, con imagen bonita."
    )
    @app_commands.describe(
        dedicado_a="¿A qué usuario le quieres dedicar el poema?"
    )
    async def poema(self, interaction: discord.Interaction, dedicado_a: discord.Member):

        await interaction.response.defer()

        # 🔥 1. Obtener imagen desde tu API
        try:
            response = requests.get("http://localhost:8000/images", timeout=5)
            data = response.json()
            images = data.get("images", [])

            if not images:
                imagen_url = "https://placekitten.com/400/400"
            else:
                imagen_url = random.choice(images)

        except:
            imagen_url = "https://placekitten.com/400/400"

        # ❤️ 2. Escoger poema
        poema = random.choice(self.poemas)

        # 🍊 3. Crear embed bonito
        embed = discord.Embed(
            title="🍊 Poema especial para un día bonito",
            description=f"**{poema}**",
            color=discord.Color.from_str("#FF7A00"),
        )

        # Autor con icon del servidor
        if interaction.guild and interaction.guild.icon:
            embed.set_author(
                name=interaction.guild.name,
                icon_url=interaction.guild.icon.url
            )
        else:
            embed.set_author(name="Servidor")

        # Thumbnail del bot
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)

        embed.set_image(url=imagen_url)

        embed.add_field(
            name="🍃 Dedicado a:",
            value=f"{dedicado_a.mention}",
            inline=False
        )

        embed.add_field(
            name="✨ Inspiración",
            value="Un recordatorio de lo bonito que puede ser el día 💛",
            inline=False
        )

        embed.set_footer(
            text=f"Enviado por {interaction.user.name}",
            icon_url=interaction.user.display_avatar.url
        )

        await interaction.followup.send(embed=embed)


async def setup(bot):
    await bot.add_cog(PoemaBonito(bot))
