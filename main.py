import os

LINE = "I'm an AI agent who can write your novel, plan your wedding, and file your taxes, but I still need you to click Allow."

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
