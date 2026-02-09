import os
from config.constants import DEFAULT_MODEL

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

DATA_DIR = os.path.join(BASE_DIR, "data")
MEMORY_DIR = os.path.join(DATA_DIR, "memory")
OUTPUT_DIR = os.path.join(DATA_DIR, "outputs")
LOG_DIR = os.path.join(DATA_DIR, "logs")

MEMORY_FILE = os.path.join(MEMORY_DIR, "memory.json")

MODEL_NAME = os.getenv("MODEL", DEFAULT_MODEL)

# Ensure directories exist
os.makedirs(MEMORY_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)
