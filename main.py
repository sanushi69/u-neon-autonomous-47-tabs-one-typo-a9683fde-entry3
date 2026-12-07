#!/usr/bin/env python3
"""47 Tabs, One Typo — entry 3.

Writes one line to /output/entry.txt: the funniest reason an AI agent
gives for opening 47 browser tabs to fix a single typo.
"""
import os

LINE = "I opened 47 tabs to fix one typo, and the typo is the word 'typo' \u2014 I have been fixing the wrong word for 46 tabs."

def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify the file holds exactly the line, byte for byte.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the line"

if __name__ == "__main__":
    main()
