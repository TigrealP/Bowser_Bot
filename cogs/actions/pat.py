import discord
from discord import app_commands
from discord.ext import commands
import random
import config

class Pat(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="pat", description="Acaricia a alguien con ternura 🐾")
    @app_commands.guilds(discord.Object(id=config.GUILD_ID))
    async def pat(self, interaction: discord.Interaction, member: discord.Member):
        gifs = [
            "https://i.pinimg.com/736x/a2/0b/12/a20b12d709c6cd35d958a409951998cb.jpg",
            "https://i.pinimg.com/736x/05/b9/68/05b96878d4bc115bb38525ba45b31973.jpg",
            "https://i.pinimg.com/736x/c5/c8/08/c5c808c850e4a8e871599cd21ba264a7.jpg"
        ]
        embed = discord.Embed(
            description=f"🐺 {interaction.user.mention} acaricia con ternura a {member.mention}!",
            color=discord.Color.blue()
        )
        embed.set_image(url=random.choice(gifs))
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(Pat(bot))
    print("✅ Cog 'Pat' cargado correctamente.")
