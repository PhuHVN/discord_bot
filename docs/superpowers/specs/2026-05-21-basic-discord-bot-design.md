# Basic Discord Bot Design

## Goal

Create a minimal Python Discord bot scaffold using `discord.py` that can be installed, configured with a token, and run locally.

## Files

- `main.py`: Reads `DISCORD_TOKEN` from `.env`, creates a `commands.Bot`, logs readiness, and exposes a `!ping` command.
- `.env.example`: Shows the required token variable without storing a real secret.
- `requirements.txt`: Lists runtime dependencies.
- `.gitignore`: Keeps local secrets and Python cache files out of source control.
- `README.md`: Documents setup and run commands.

## Runtime Behavior

The bot uses the command prefix `!`. When ready, it prints the bot user to the console. The `!ping` command replies with `Pong!`.

## Error Handling

If `DISCORD_TOKEN` is missing, `main.py` raises a clear runtime error before connecting.

## Verification

Use a small standard-library `unittest` suite to verify the scaffold files exist, `main.py` is syntactically valid, and core source markers are present.
