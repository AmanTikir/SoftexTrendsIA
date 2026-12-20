import pytest
from unittest.mock import patch, MagicMock
import openai

from src.config import carregar_configuracao
from src.prompt_builder import validar_produto, construir_mensagens
from src.llm_client import consultar_llm
from src.exceptions import ErroConfiguracao, ErroEntradaUsuario, ErroComunicacaoLLM

@patch("src.config.load_dotenv")
def test_configuracao_ausente(mock_load_dotenv, monkeypatch):
    monkeypatch.setenv("DEVEL_API_KEY", "")
    monkeypatch.setenv("DEVEL_BASE_URL", "https://llm-internal.softex:9001/v1")
    monkeypatch.setenv("DEVEL_MODEL_NAME", "qwen3.5:9b-q4_K_M")
    
    with pytest.raises(ErroConfiguracao):
        carregar_configuracao()

def test_entrada_vazia_dispara_erro():
    with pytest.raises(ErroEntradaUsuario):
        validar_produto("   ")

def test_construcao_prompt_sucesso():
    mensagens = construir_mensagens("  Fritadeira Air Fryer  ")
    assert len(mensagens) == 2
    assert mensagens[0]["role"] == "system"
    assert "Fritadeira Air Fryer" in mensagens[1]["content"]

@patch("src.llm_client.openai.OpenAI")
def test_chamada_llm_sucesso(mock_openai):
    mock_resposta = MagicMock()
    mock_resposta.choices[0].message.content = "1. Capacidade em litros..."
    mock_openai.return_value.chat.completions.create.return_value = mock_resposta

    config = {"base_url": "https://teste/v1", "api_key": "chave_fake", "model": "modelo_teste"}
    resultado = consultar_llm([{"role": "user", "content": "Air Fryer"}], config)
    
    assert "Capacidade em litros" in resultado

@patch("src.llm_client.openai.OpenAI")
def test_chamada_llm_servidor_indisponivel(mock_openai):
    mock_openai.return_value.chat.completions.create.side_effect = openai.APIConnectionError(
        request=MagicMock()
    )

    config = {"base_url": "https://teste/v1", "api_key": "chave_fake", "model": "modelo_teste"}
    with pytest.raises(ErroComunicacaoLLM) as exc_info:
        consultar_llm([{"role": "user", "content": "Air Fryer"}], config)
    
    assert "temporariamente indisponível" in str(exc_info.value)
