import discord
from discord import app_commands
from discord.ext import commands
import random
import config

class Hug(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="hug", description="Abraza tiernamente a alguien 🦊")
    @app_commands.guilds(discord.Object(id=config.GUILD_ID))
    async def hug(self, interaction: discord.Interaction, member: discord.Member):
        gifs = [
            "https://pbs.twimg.com/media/F2tFg1MXUAgL3BJ?format=jpg&name=medium",
            "https://i.pinimg.com/736x/38/aa/b9/38aab9d0b28c6a41e9ccf21caffcf0f1.jpg",
            "https://i.pinimg.com/1200x/b7/8e/b8/b78eb8f11dae2a0737c9fa63614e65d4.jpg"
        ]
        embed = discord.Embed(
            description=f"🤗 {interaction.user.mention} abraza tiernamente a {member.mention}!",
            color=discord.Color.pink()
        )
        embed.set_image(url=random.choice(gifs))
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(Hug(bot))
    print("✅ Cog 'Hug' cargado correctamente.")
