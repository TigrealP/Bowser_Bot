import discord
from discord import app_commands
from discord.ext import commands
import random
import config

class Kiss(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="kiss", description="Dale un beso a alguien 💋")
    @app_commands.guilds(discord.Object(id=config.GUILD_ID))
    async def kiss(self, interaction: discord.Interaction, member: discord.Member):
        gifs = [
            "https://i.pinimg.com/1200x/74/99/ef/7499ef96db47d907312ad1e8ed59b913.jpg",
            "https://i.pinimg.com/736x/bc/7e/c6/bc7ec64e8e11e68b231603457b2990a5.jpg",
            "https://i.pinimg.com/736x/02/74/b8/0274b8fc8235fe6ea4d1bd29ff63daf3.jpg"
        ]
        embed = discord.Embed(
            description=f"💞 {interaction.user.mention} besa suavemente a {member.mention}! 💋",
            color=discord.Color.red()
        )
        embed.set_image(url=random.choice(gifs))
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(Kiss(bot))
    print("✅ Cog 'Kiss' cargado correctamente.")
