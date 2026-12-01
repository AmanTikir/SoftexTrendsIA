import os
from dotenv import load_dotenv

load_dotenv()

def carregar_configuracao() -> dict:
    return {
        "api_url": os.getenv("DEVEL_API_URL"),
        "api_key": os.getenv("DEVEL_API_KEY"),
        "model": os.getenv("DEVEL_MODEL_NAME"),
    }