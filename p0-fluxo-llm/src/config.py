import os
from dotenv import load_dotenv

load_dotenv()

def carregar_configuracao() -> dict:
    return {
        "base_url": os.getenv("DEVEL_BASE_URL", "https://llm-internal.softex:9001/v1"),
        "api_key": os.getenv("DEVEL_API_KEY", "anything"),
        "model": os.getenv("DEVEL_MODEL_NAME", "qwen3.5:9b-q4_K_M"),
    }
