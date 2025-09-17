#!/usr/bin/env python3
"""Simple test for Discord Reader Bot."""

import json
import subprocess
import time
from pathlib import Path

def test_bot_running():
    """Check if bot process is running."""
    result = subprocess.run(['pgrep', '-f', 'discord-reader.*bot.py'],
                          capture_output=True, text=True)
    if result.returncode == 0:
        print("✅ Bot is running")
        return True
    else:
        print("❌ Bot is not running")
        return False

def test_read_messages():
    """Check if we can read messages from JSON log."""
    log_dir = Path('./logs')
    json_files = list(log_dir.glob('*.json'))

    if not json_files:
        print("❌ No log files found")
        return False

    latest_log = sorted(json_files)[-1]
    try:
        with open(latest_log, 'r') as f:
            lines = f.readlines()
            if lines:
                # Try to parse last message
                json.loads(lines[-1])
                print(f"✅ Can read messages ({len(lines)} total)")
                return True
    except:
        print("❌ Cannot read/parse messages")
        return False

def test_new_messages():
    """Check if new messages are being logged."""
    log_dir = Path('./logs')
    json_files = list(log_dir.glob('*.json'))

    if not json_files:
        print("❌ No log files to monitor")
        return False

    latest_log = sorted(json_files)[-1]

    # Count initial messages
    with open(latest_log, 'r') as f:
        initial_count = len(f.readlines())

    print(f"   Current message count: {initial_count}")
    print("\n   ⚠️  ACTION REQUIRED: Send a test message in Discord NOW!")
    print("   You have 10 seconds to send a message in the monitored channel...")
    print("   Waiting", end="", flush=True)

    # Wait and check for new messages
    for i in range(10):
        time.sleep(1)
        print(".", end="", flush=True)
        with open(latest_log, 'r') as f:
            new_count = len(f.readlines())

        if new_count > initial_count:
            print(f"\n✅ New message detected! ({new_count - initial_count} new)")
            return True

    print("\n❌ No new messages detected (did you send a message in Discord?)")
    return False

if __name__ == "__main__":
    print("Discord Bot Tests")
    print("-" * 40)

    results = []
    results.append(test_bot_running())
    results.append(test_read_messages())
    results.append(test_new_messages())

    print("-" * 40)
    passed = sum(1 for r in results if r is True)
    print(f"Results: {passed}/3 tests passed")