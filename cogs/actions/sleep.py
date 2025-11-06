import discord
from discord import app_commands
from discord.ext import commands
import random
import config

class Sleep(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="sleep", description="¡Duerme juntito a alguien! 😻")
    @app_commands.guilds(discord.Object(id=config.GUILD_ID))
    async def sleep(self, interaction: discord.Interaction, member: discord.Member):
        gifs = [
            "https://i.pinimg.com/1200x/4e/68/e6/4e68e682da2aee77acc408c530cba243.jpg",
            "https://i.pinimg.com/1200x/4a/0a/46/4a0a463d65310018e14c3c86cf25df46.jpg",
            "https://pbs.twimg.com/media/GliOTsMWoAATatm?format=jpg&name=medium",
            "https://cdn.discordapp.com/attachments/1434789147737849859/1435507838402428939/G469EBwbQAA3W5B.jpg?ex=690c385b&is=690ae6db&hm=186acd8e2aa09994293b1a3394de9695859089bb0bf95ea7c748b427ce6b0229&",
            "https://pbs.twimg.com/media/FuKmcWHakAAhnS-?format=jpg&name=large",
            "https://pbs.twimg.com/media/GULqncBXAAA3AP7?format=jpg&name=4096x4096",
            "https://pbs.twimg.com/media/F9xSH9ZaIAA5nzP?format=jpg&name=4096x4096",
            "https://pbs.twimg.com/media/Gwk5ntOXoAIO4cf?format=jpg&name=large",
            "https://pbs.twimg.com/media/Eag8AUlWAAAZ_ce?format=jpg&name=4096x4096",
            "https://d.furaffinity.net/art/vhkansfweer/1642945445/1642945445.vhkansfweer_clay_mimir.jpg"
        ]
        embed = discord.Embed(
            description=f"🤗 {interaction.user.mention} duerme tranquilamente con {member.mention}!",
            color=discord.Color.orange()
        )
        embed.set_image(url=random.choice(gifs))
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(Sleep(bot))
    print("✅ Cog 'Sleep' cargado correctamente.")
