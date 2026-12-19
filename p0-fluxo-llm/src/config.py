import os
from dotenv import load_dotenv
from src.exceptions import ErroConfiguracao

def carregar_configuracao() -> dict:
    """Carrega e valida as variáveis de ambiente necessárias para o LLM da Devel."""
    load_dotenv()

    base_url = os.getenv("DEVEL_BASE_URL", "https://llm-internal.softex:9001/v1").strip()
    api_key = os.getenv("DEVEL_API_KEY", "anything").strip()
    model = os.getenv("DEVEL_MODEL_NAME", "qwen3.5:9b-q4_K_M").strip()

    if not base_url:
        raise ErroConfiguracao("A variável DEVEL_BASE_URL não está configurada.")
    if not api_key or api_key == "coloque_sua_chave_aqui":
        raise ErroConfiguracao("A variável DEVEL_API_KEY está ausente ou mantém o valor de exemplo.")
    if not model:
        raise ErroConfiguracao("A variável DEVEL_MODEL_NAME não está configurada.")

    return {
        "base_url": base_url,
        "api_key": api_key,
        "model": model,
    }
