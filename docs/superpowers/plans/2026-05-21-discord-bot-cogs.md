# Discord Bot COG Refactor Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Move Discord slash commands into a COG-based structure.

**Architecture:** `main.py` owns bot lifecycle and extension loading. `cogs/general.py` owns general slash commands and exposes the standard `setup(bot)` extension entrypoint.

**Tech Stack:** Python, `discord.py`, `python-dotenv`, standard-library `unittest`.

---

### Task 1: COG Scaffold Tests

**Files:**
- Modify: `tests/test_scaffold.py`

- [ ] **Step 1: Write failing tests**

```python
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ScaffoldTests(unittest.TestCase):
    def test_expected_scaffold_files_exist(self):
        for relative_path in [
            "main.py",
            ".env.example",
            "requirements.txt",
            ".gitignore",
            "README.md",
            "cogs/__init__.py",
            "cogs/general.py",
        ]:
            self.assertTrue((ROOT / relative_path).is_file(), f"Missing {relative_path}")

    def test_main_py_loads_cogs_and_syncs_slash_commands(self):
        source = (ROOT / "main.py").read_text(encoding="utf-8")

        compile(source, str(ROOT / "main.py"), "exec")
        self.assertIn("commands.Bot", source)
        self.assertIn('command_prefix="!"', source)
        self.assertIn("DISCORD_TOKEN", source)
        self.assertIn("COGS_DIR", source)
        self.assertIn("await bot.load_extension", source)
        self.assertIn("self.tree.sync", source)
        self.assertNotIn("@bot.tree.command", source)

    def test_general_cog_contains_slash_commands(self):
        source = (ROOT / "cogs" / "general.py").read_text(encoding="utf-8")

        compile(source, str(ROOT / "cogs" / "general.py"), "exec")
        self.assertIn("class General", source)
        self.assertIn("commands.Cog", source)
        self.assertIn('@app_commands.command(name="ping"', source)
        self.assertIn('@app_commands.command(name="hello"', source)
        self.assertIn('@app_commands.command(name="commands"', source)
        self.assertIn("Pong slash", source)
        self.assertIn("Hello!", source)
        self.assertIn("async def setup", source)
        self.assertIn("await bot.add_cog", source)

    def test_readme_documents_cog_extension_point(self):
        source = (ROOT / "README.md").read_text(encoding="utf-8")

        self.assertIn("`/hello`", source)
        self.assertIn("cogs/general.py", source)
        self.assertIn("async def setup(bot)", source)


if __name__ == "__main__":
    unittest.main()
```

- [ ] **Step 2: Run tests and verify failure**

Run: `py -m unittest discover -s tests -v`

Expected: FAIL before implementation because `cogs/general.py` does not exist.

### Task 2: Move Commands Into COG

**Files:**
- Modify: `main.py`
- Create: `cogs/__init__.py`
- Create: `cogs/general.py`
- Modify: `README.md`

- [ ] **Step 1: Refactor `main.py`**

```python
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
    print(f"Logged in as {bot.user}")


if __name__ == "__main__":
    bot.run(TOKEN)
```

- [ ] **Step 2: Create `cogs/general.py`**

```python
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
```

- [ ] **Step 3: Update README**

Document `/ping`, `/hello`, `/commands`, plus examples for adding a command to `cogs/general.py` and creating a new COG file with `async def setup(bot)`.

### Task 3: Verify

**Files:**
- Read: `tests/test_scaffold.py`

- [ ] **Step 1: Run tests**

Run: `py -m unittest discover -s tests -v`

Expected: PASS if the local Python launcher works.

- [ ] **Step 2: Fallback marker verification**

Run PowerShell `Select-String` checks for `await bot.load_extension`, `@app_commands.command(name="hello"`, `async def setup(bot)`, and README COG instructions.
