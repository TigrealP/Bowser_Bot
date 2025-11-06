import discord
from discord import app_commands
from discord.ext import commands
import random
import config

class Howl(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="howl", description="Aúlla con alguien bajo la luna 🌕")
    @app_commands.guilds(discord.Object(id=config.GUILD_ID))
    async def howl(self, interaction: discord.Interaction, member: discord.Member):
        gifs = [
            "https://i.pinimg.com/736x/6f/22/2e/6f222e1b63fcf45638dcfbf4198f9bb4.jpg",
            "https://i.pinimg.com/736x/7c/03/60/7c0360a13f8c05fa26e6ab71888deab7.jpg",
            "https://i.pinimg.com/736x/a1/44/76/a14476b69b20f68b624c24543c8e91b7.jpg"
        ]
        embed = discord.Embed(
            description=f"🌕 {interaction.user.mention} aúlla junto a {member.mention}! 🐺",
            color=discord.Color.dark_gray()
        )
        embed.set_image(url=random.choice(gifs))
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(Howl(bot))
    print("✅ Cog 'Howl' cargado correctamente.")
