# Basic Discord Bot Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a minimal `discord.py` bot scaffold with setup documentation.

**Architecture:** Keep the starter bot in a single `main.py` file. Store the token in `.env`, document the install/run flow, and avoid cogs until the project needs more commands.

**Tech Stack:** Python, `discord.py`, `python-dotenv`, standard-library `unittest`.

---

### Task 1: Scaffold Verification Tests

**Files:**
- Create: `tests/test_scaffold.py`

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
        ]:
            self.assertTrue((ROOT / relative_path).is_file(), f"Missing {relative_path}")


    def test_main_py_has_basic_discord_bot_structure(self):
        source = (ROOT / "main.py").read_text(encoding="utf-8")

        compile(source, str(ROOT / "main.py"), "exec")
        self.assertIn("commands.Bot", source)
        self.assertIn('command_prefix="!"', source)
        self.assertIn("DISCORD_TOKEN", source)
        self.assertIn("@bot.command", source)
        self.assertIn("Pong!", source)


if __name__ == "__main__":
    unittest.main()
```

- [ ] **Step 2: Run tests and verify failure**

Run: `python -m unittest discover -s tests -v`

Expected: FAIL because scaffold files do not exist yet.

### Task 2: Basic Bot Files

**Files:**
- Create: `main.py`
- Create: `.env.example`
- Create: `requirements.txt`
- Create: `.gitignore`
- Create: `README.md`

- [ ] **Step 1: Create the minimal bot implementation**

```python
import os

import discord
from discord.ext import commands
from dotenv import load_dotenv


load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    raise RuntimeError("Missing DISCORD_TOKEN in environment or .env file")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")


if __name__ == "__main__":
    bot.run(TOKEN)
```

- [ ] **Step 2: Add environment example**

```text
DISCORD_TOKEN=your_bot_token_here
```

- [ ] **Step 3: Add dependencies**

```text
discord.py
python-dotenv
```

- [ ] **Step 4: Add ignore rules**

```text
.env
__pycache__/
*.py[cod]
.pytest_cache/
.venv/
venv/
```

- [ ] **Step 5: Add README**

```markdown
# Discord Bot

Basic Python Discord bot using `discord.py`.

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

- `!ping`: replies with `Pong!`
```

### Task 3: Verify Scaffold

**Files:**
- Read: `tests/test_scaffold.py`

- [ ] **Step 1: Run verification**

Run: `python -m unittest discover -s tests -v`

Expected: PASS.
