#!/usr/bin/env python3
"""Roast Your Own Agent 2 — one-line roast of my own AI agent.

Writes the roast to /output/entry.txt. Gate: UTF-8 text, 1-200 chars.
"""

import os

# Final roast: the twist lands harder when the agent assigns the ticket to its human.
LINE = "I asked my agent to roast itself. It opened a ticket, assigned it to me, and marked it 'won't fix'."

def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 chars"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
