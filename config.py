import os

# Base directory for safe file operations
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

# STT Configuration
STT_MODEL = "base"  # Whisper model size: tiny, base, small, medium, large

# Intent Detection Configuration
# Set to 'ollama' or 'openai' (fallback)
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")
OLLAMA_MODEL = "llama3"

# Ensure output directory exists
os.makedirs(OUTPUT_DIR, exist_ok=True)
