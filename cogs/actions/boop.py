import discord
from discord import app_commands
from discord.ext import commands
import random
import config

class Boop(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="boop", description="Toca suavemente la nariz de alguien 🦊")
    @app_commands.guilds(discord.Object(id=config.GUILD_ID))
    async def boop(self, interaction: discord.Interaction, member: discord.Member):
        gifs = [
            "https://i.pinimg.com/736x/5b/4a/03/5b4a03c07e49c19df9943b59a92dfec0.jpg",
            "https://i.pinimg.com/736x/30/9d/7d/309d7deab28c7dba23f6f4e45ddf45c0.jpg",
            "https://i.pinimg.com/736x/8e/63/f3/8e63f3470c84b8a60e48de11ee239d42.jpg"
        ]
        embed = discord.Embed(
            description=f"🦊 {interaction.user.mention} le da un suave boop a {member.mention}! 💕",
            color=discord.Color.orange()
        )
        embed.set_image(url=random.choice(gifs))
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(Boop(bot))
    print("✅ Cog 'Boop' cargado correctamente.")
