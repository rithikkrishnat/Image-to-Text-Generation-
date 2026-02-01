from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "uploads"

# Local Settings
OLLAMA_BASE_URL = "http://localhost:11434"
VLM_MODEL = "qwen2.5-vl"    # Must match what you pulled in Ollama
LLM_MODEL = "qwen2.5:1.5b"
RUN_LOCAL = True