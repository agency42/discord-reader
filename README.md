# Discord Reader Bot

Discord bot that monitors channels and logs messages to JSON files for Claude analysis on Teamputer.

## Status: ✅ Implemented

## Overview

This bot will:
- Monitor specified Discord channels in real-time
- Log all messages to structured JSON files
- Include message content, metadata, and context
- Provide easy parsing for Claude agents on Teamputer
- Support backfill of message history when first deployed

## Project Plan

### Phase 1: Core Bot Setup
- [x] Research Discord.py library and requirements
- [ ] Create Discord application and bot token
- [ ] Set up Python environment and dependencies
- [ ] Implement basic bot connection and message listening
- [ ] Test message capture functionality

### Phase 2: JSON Logging System
- [ ] Design JSON schema for message storage
- [ ] Implement file-based logging with rotation
- [ ] Add timestamp indexing for efficient searching
- [ ] Include message metadata (author, channel, reactions, etc.)
- [ ] Handle different message types (text, embeds, attachments)

### Phase 3: Configuration & Management
- [ ] Add configuration file for channels to monitor
- [ ] Implement channel filtering and selection
- [ ] Add logging controls (start/stop, log levels)
- [ ] Create status reporting and health checks

### Phase 4: Teamputer Integration
- [ ] Deploy to Teamputer server
- [ ] Set up as systemd service for auto-restart
- [ ] Create Claude-friendly reading interface
- [ ] Test end-to-end with Claude operations

## Technical Requirements

### Dependencies
```bash
uv sync
```

### Discord Bot Permissions Needed
- **Read Messages**: To access channel content
- **Read Message History**: To backfill previous messages
- **View Channels**: To see channel list

### Discord Intents Required
```python
intents = discord.Intents.default()
intents.message_content = True  # Privileged intent - must enable in Discord Developer Portal
intents.messages = True
```

### Environment Variables
```bash
DISCORD_BOT_TOKEN=your_bot_token_here
CHANNELS_TO_MONITOR=channel_id1,channel_id2,channel_id3
LOG_DIRECTORY=./logs
LOG_ROTATION_SIZE=10MB
MAX_LOG_FILES=50
```

## JSON Schema Design

### Message Log Format
```json
{
  "timestamp": "2025-09-16T12:34:56.789Z",
  "message_id": "1234567890123456789",
  "channel": {
    "id": "987654321098765432",
    "name": "general",
    "guild_name": "Agency42"
  },
  "author": {
    "id": "555666777888999000",
    "name": "username",
    "display_name": "Display Name",
    "bot": false
  },
  "content": "Message text content here",
  "attachments": [
    {
      "filename": "image.png",
      "url": "https://cdn.discordapp.com/...",
      "size": 1024000
    }
  ],
  "embeds": [...],
  "reactions": [
    {
      "emoji": "👍",
      "count": 3,
      "users": ["user1", "user2", "user3"]
    }
  ],
  "thread_info": {
    "is_thread": false,
    "parent_channel": null
  },
  "edited_timestamp": null,
  "type": "default"
}
```

### Daily Log File Structure
```
logs/
├── 2025-09-16.json          # Daily message log
├── 2025-09-15.json
├── channels.json            # Channel metadata
└── bot_status.json          # Bot health and status
```

## File Structure
```
local-discord-reader/
├── README.md                # This file
├── requirements.txt         # Python dependencies
├── .env.example            # Environment template
├── config.yaml             # Bot configuration
├── src/
│   ├── __init__.py
│   ├── bot.py              # Main bot logic
│   ├── logger.py           # JSON logging system
│   ├── config.py           # Configuration management
│   └── utils.py            # Helper functions
├── logs/                   # JSON log files (gitignored)
├── tests/
│   ├── test_logger.py
│   └── test_config.py
└── scripts/
    ├── setup.py            # Initial setup script
    ├── deploy.sh           # Teamputer deployment
    └── read_logs.py        # Test script for Claude
```

## Usage for Claude

### Reading Recent Messages
```python
# Example for Claude to read logs
import json
from datetime import datetime

def read_recent_messages(hours_back=24):
    with open('logs/2025-09-16.json', 'r') as f:
        messages = [json.loads(line) for line in f]

    # Filter by time, channel, etc.
    return messages
```

### Common Queries Claude Can Handle
- "What were the main topics discussed in #general today?"
- "Show me all messages from @username in the last 6 hours"
- "Find messages containing 'project update' from this week"
- "Summarize the action items mentioned in #team-planning"

## Security Considerations

- Bot token stored securely in environment variables
- No sensitive data logged (DMs are ignored by default)
- Log files rotated to prevent disk space issues
- Read-only bot permissions (cannot send messages)
- Configurable channel filtering to avoid logging private discussions

## Development Notes

## Setup

### Prerequisites
- Python 3.9+
- [uv](https://github.com/astral-sh/uv) package manager
- Discord bot token and channel IDs

### Installation

```bash
# Install dependencies with uv
uv sync

# Copy environment template
cp .env.example .env

# Edit .env with your Discord bot token and channel IDs
```

### Running

```bash
# Run the bot
uv run python run.py

# Or use the project script
uv run discord-reader
```

### Development

```bash
# Install with dev dependencies
uv sync --dev

# Run tests
uv run pytest

# Format code
uv run black .
uv run isort .

# Type checking
uv run mypy .
```

### Testing
- Use a test Discord server for development
- Monitor bot behavior in controlled environment
- Verify JSON output format before deployment

### Deployment to Teamputer
- Transfer repository to Teamputer
- Set up systemd service for auto-restart
- Configure log rotation with logrotate
- Test Claude access to log files

## Next Steps

1. **Get Discord Bot Token**: Create Discord application and generate bot token
2. **Set Up Development Environment**: Install Python dependencies and configure
3. **Implement Core Bot**: Basic message listening and JSON logging
4. **Test Locally**: Verify functionality with test Discord server
5. **Deploy to Teamputer**: Move to production environment and integrate with Claude

---

*Project created: 2025-09-16*
*For: Agency42 Teamputer operations enhancement*
*Integration target: Teamputer MCP-enabled Claude agents*