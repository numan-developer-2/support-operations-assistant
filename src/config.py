import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(override=True)

# Paths
ROOT_DIR = Path(__file__).parent.parent
DATA_DIR = ROOT_DIR / "data"
POLICIES_DIR = DATA_DIR / "policies"
ORDERS_FILE = DATA_DIR / "orders.json"
CACHE_DIR = ROOT_DIR / "outputs" / "cache"
REPORTS_DIR = ROOT_DIR / "reports"

# Ensure dirs exist
CACHE_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

# App Config
ANSWER_MODE = os.getenv("ANSWER_MODE", "extractive")
TOP_K = 3
THRESHOLD = 0.16  # Calibrated: separates 0.1553 (unsupported) and 0.1716 (answerable)
TIMEOUT_MS = 10000
MAX_RETRIES = 1

# API Config
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_ID = os.getenv("MODEL_ID")

class ConfigError(Exception):
    pass

def validate_llm_config():
    if not GEMINI_API_KEY or GEMINI_API_KEY == "your_api_key_here":
        raise ConfigError("GEMINI_API_KEY is missing or invalid in .env")
    if not MODEL_ID or MODEL_ID == "your_model_id_here":
        raise ConfigError("MODEL_ID is missing or invalid in .env")
