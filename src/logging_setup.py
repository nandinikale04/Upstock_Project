import logging
import os
from dotenv import load_dotenv

# Load environment variables
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
ENV_PATH = os.path.join(BASE_DIR, "config", ".env")
load_dotenv(ENV_PATH)

# Read log file path from .env (or default)
LOG_FILE = os.getenv("LOG_FILE", os.path.join(BASE_DIR, "logs", "system_log.txt"))
os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

# --- Logger Configuration ---
logger = logging.getLogger("UpstoxM2")
logger.setLevel(logging.INFO)

# File Handler (writes logs to file)
file_handler = logging.FileHandler(LOG_FILE)
file_handler.setLevel(logging.INFO)

# Console Handler (prints logs to terminal)
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

# Log format
formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# Add handlers to logger (only once)
if not logger.hasHandlers():
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

# --- Test message (optional) ---
if __name__ == "__main__":
    logger.info("Logger setup complete.")
