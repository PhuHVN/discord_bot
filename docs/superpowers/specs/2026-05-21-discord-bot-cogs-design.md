# Discord Bot COG Refactor Design

## Goal

Refactor the bot from a single-command file into a COG-based structure so commands are easier to extend.

## Files

- `main.py`: Loads environment variables, creates the bot, loads COG extensions from `cogs/`, syncs slash commands, and starts the bot.
- `cogs/__init__.py`: Marks `cogs` as a Python package.
- `cogs/general.py`: Contains general slash commands: `/ping`, `/hello`, and `/commands`.
- `README.md`: Documents slash commands and how to add new commands or COG files.
- `tests/test_scaffold.py`: Verifies the expected COG scaffold and command markers.

## Runtime Behavior

The bot keeps slash commands. On startup, it loads every Python file in `cogs/` except private files, syncs the app command tree, then connects to Discord. The `/ping`, `/hello`, and `/commands` behavior stays the same.

## Extension Model

Small, general-purpose commands go in `cogs/general.py`. Larger feature groups can be added as new COG files such as `cogs/admin.py` or `cogs/music.py`, each exposing `async def setup(bot)`.
