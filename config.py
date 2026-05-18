import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Project Paths
BASE_DIR = Path(__file__).resolve().parent
CORE_DIR = BASE_DIR / "core"
VOICE_DIR = BASE_DIR / "voice"
TOOLS_DIR = BASE_DIR / "tools"
UI_DIR = BASE_DIR / "ui"
UTILS_DIR = BASE_DIR / "utils"
DB_PATH = BASE_DIR / "friday_memory.db"
CHROMA_DB_PATH = BASE_DIR / "chroma_db"

# API Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Settings
WAKE_WORD = os.getenv("WAKE_WORD", "hey you").lower()
ASSISTANT_NAME = os.getenv("ASSISTANT_NAME", "Friday")
VOICE_NAME = os.getenv("VOICE_NAME", "en-US-JennyNeural") # Edge-TTS voice

# Preferences
DEFAULT_LLM_PROVIDER = os.getenv("DEFAULT_LLM_PROVIDER", "google") # 'google' or 'openai'
