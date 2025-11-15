import discord
from discord.ext import commands
from discord import app_commands

class FixCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="fixcomandos",
        description="Repara los comandos duplicados y vuelve a sincronizar todo."
    )
    async def fixcomandos(self, interaction: discord.Interaction):

        await interaction.response.send_message(
            "🔧 Reparando comandos… espera un momento.", ephemeral=True
        )

        try:
            # Borra todos los comandos globales
            self.bot.tree.clear_commands()

            # Vuelve a sincronizar GLOBAL
            synced = await self.bot.tree.sync()

            await interaction.followup.send(
                f"✅ Comandos reparados.\n**{len(synced)} comandos sincronizados.**",
                ephemeral=True
            )
        except Exception as e:
            await interaction.followup.send(
                f"❌ Error: `{e}`",
                ephemeral=True
            )


async def setup(bot):
    await bot.add_cog(FixCommands(bot))
