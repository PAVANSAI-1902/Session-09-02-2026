import json
import os
from config.settings import MEMORY_FILE
from config.constants import MAX_MEMORY_ITEMS


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return []

    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory, f, indent=2)


def add_memory(user, agent):
    memory = load_memory()
    memory.append({"user": user, "agent": agent})
    memory = memory[-MAX_MEMORY_ITEMS:]
    save_memory(memory)


def memory_to_text():
    memory = load_memory()
    if not memory:
        return "No memory."

    text = ""
    for m in memory:
        text += f"User: {m['user']}\nAgent: {m['agent']}\n"
    return text
