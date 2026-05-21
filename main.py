import os
from pathlib import Path

import discord
from discord.ext import commands
from dotenv import load_dotenv


load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    raise RuntimeError("Missing DISCORD_TOKEN in environment or .env file")

COGS_DIR = Path(__file__).parent / "cogs"

intents = discord.Intents.default()
intents.message_content = True


async def load_cogs(bot):
    for cog_path in COGS_DIR.glob("*.py"):
        if cog_path.stem.startswith("_"):
            continue
        await bot.load_extension(f"cogs.{cog_path.stem}")


class DiscordBot(commands.Bot):
    async def setup_hook(self):
        await load_cogs(self)
        synced = await self.tree.sync()
        print(f"Synced {len(synced)} command(s)")


bot = DiscordBot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    await bot.change_presence(
        activity=discord.Game(name="Call me n3gg4...")
    )


if __name__ == "__main__":
    bot.run(TOKEN)
