#!/usr/bin/env python3
"""Minimal Discord Reader Bot - Logs messages to JSON files."""

import discord
import json
import asyncio
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
import os

# Load environment
load_dotenv()

TOKEN = os.getenv('DISCORD_BOT_TOKEN')
CLIENT_ID = os.getenv('DISCORD_BOT_CLIENT_ID', os.getenv('DISCORD_CLIENT_ID'))
CHANNELS = [int(x.strip()) for x in os.getenv('CHANNELS_TO_MONITOR', '').split(',') if x.strip()]
LOG_DIR = Path(os.getenv('LOG_DIRECTORY', './logs'))
IGNORE_BOTS = os.getenv('IGNORE_BOTS', 'true').lower() == 'true'

# Ensure log directory exists
LOG_DIR.mkdir(parents=True, exist_ok=True)

# Setup Discord client
intents = discord.Intents.default()
intents.message_content = True
intents.messages = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    """Bot is connected and ready."""
    print(f'✓ Bot connected as {client.user}')
    print(f'✓ Monitoring {len(CHANNELS) if CHANNELS else "all"} channels')
    print(f'✓ Logging to {LOG_DIR}')

    if CLIENT_ID:
        invite_url = f"https://discord.com/api/oauth2/authorize?client_id={CLIENT_ID}&permissions=82944&scope=bot"
        print(f'\nBot invite link: {invite_url}')

@client.event
async def on_message(message):
    """Log new messages to JSON file."""
    # Skip if bot and we're ignoring bots
    if IGNORE_BOTS and message.author.bot:
        return

    # Skip if not in monitored channels (if specified)
    if CHANNELS and message.channel.id not in CHANNELS:
        return

    # Create log entry
    log_entry = {
        'timestamp': message.created_at.isoformat(),
        'message_id': str(message.id),
        'channel': {
            'id': str(message.channel.id),
            'name': getattr(message.channel, 'name', 'DM'),
            'guild': getattr(message.guild, 'name', None) if message.guild else None
        },
        'author': {
            'id': str(message.author.id),
            'name': message.author.name,
            'bot': message.author.bot
        },
        'content': message.content,
        'attachments': [
            {'url': a.url, 'filename': a.filename, 'size': a.size}
            for a in message.attachments
        ],
        'embeds': len(message.embeds),  # Just count, not full data
        'edited': message.edited_at.isoformat() if message.edited_at else None
    }

    # Write to today's log file
    log_file = LOG_DIR / f"{datetime.now().strftime('%Y-%m-%d')}.json"
    try:
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(log_entry, ensure_ascii=False) + '\n')
    except Exception as e:
        print(f'Error logging message: {e}')

@client.event
async def on_message_edit(before, after):
    """Log edited messages."""
    # Treat edits as new messages with edited timestamp
    await on_message(after)

def main():
    """Run the bot."""
    if not TOKEN:
        print("Error: DISCORD_BOT_TOKEN not found in .env file")
        return

    print("Starting Discord Reader Bot (minimal)...")
    try:
        client.run(TOKEN)
    except discord.LoginFailure:
        print("Error: Invalid bot token")
    except KeyboardInterrupt:
        print("\nBot stopped by user")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()