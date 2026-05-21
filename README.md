# Discord Bot

Basic Python Discord bot using `discord.py` and COGs.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Copy `.env.example` to `.env`, then set your bot token:

```text
DISCORD_TOKEN=your_real_bot_token
```

## Run

```powershell
python main.py
```

## Commands

- `/ping`: replies with `Pong slash`
- `/hello`: replies with `Hello!`
- `/commands`: shows the command list

## Project Structure

```text
main.py
cogs/
  __init__.py
  general.py
```

`main.py` starts the bot and loads every COG file inside `cogs/`.
`cogs/general.py` contains the general slash commands.

## Add A Command

Add small general commands in `cogs/general.py` inside the `General` class:

```python
@app_commands.command(name="command_name", description="Command description")
async def command_name(self, interaction: discord.Interaction):
    await interaction.response.send_message("Your message")
```

## Add A New COG

Create a new file such as `cogs/admin.py`:

```python
from discord.ext import commands


class Admin(commands.Cog):
    def __init__(self, bot):
        self.bot = bot


async def setup(bot):
    await bot.add_cog(Admin(bot))
```
