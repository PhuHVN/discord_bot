import discord
from discord import app_commands
from discord.ext import commands


class General(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="ping", description="Check bot status")
    async def ping(self, interaction: discord.Interaction):
        await interaction.response.send_message("Pong slash")

    @app_commands.command(name="hello", description="Say hello")
    async def hello(self, interaction: discord.Interaction):
        await interaction.response.send_message("Hello!")

    @app_commands.command(name="commands", description="Show bot commands")
    async def commands_help(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="Help Menu",
            description="Available commands",
            color=0x00FF00,
        )
        embed.add_field(name="/ping", value="Slash command: check bot status", inline=False)
        embed.add_field(name="/hello", value="Slash command: say hello", inline=False)
        await interaction.response.send_message(embed=embed)


async def setup(bot):
    await bot.add_cog(General(bot))
