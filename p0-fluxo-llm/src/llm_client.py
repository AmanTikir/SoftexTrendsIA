import openai
from src.exceptions import ErroComunicacaoLLM

def consultar_llm(mensagens: list[dict], config: dict) -> str:
    """Envia mensagens ao servidor institucional da Devel e trata falhas de comunicação."""
    try:
        client = openai.OpenAI(
            base_url=config["base_url"],
            api_key=config["api_key"],
            http_client=openai.DefaultHttpxClient(verify=False),
            timeout=300.0,
        )

        response = client.chat.completions.create(
            model=config["model"],
            messages=mensagens,
            temperature=0.4,
        )

    except openai.AuthenticationError:
        raise ErroComunicacaoLLM(
            "Falha de autenticação com o servidor da Devel. Verifique sua DEVEL_API_KEY."
        )
    except openai.APITimeoutError:
        raise ErroComunicacaoLLM(
            "O modelo institucional demorou muito para responder (timeout). Tente novamente em instantes."
        )
    except openai.APIConnectionError:
        raise ErroComunicacaoLLM(
            "Não foi possível conectar ao servidor LLM da Devel. O serviço pode estar temporariamente indisponível."
        )
    except openai.APIError as e:
        raise ErroComunicacaoLLM(
            f"O servidor institucional retornou um erro interno (código: {getattr(e, 'status_code', 'desconhecido')})."
        )
    except Exception:
        raise ErroComunicacaoLLM(
            "Ocorreu uma falha inesperada durante a comunicação com o modelo."
        )

    if not response.choices or not response.choices[0].message.content:
        raise ErroComunicacaoLLM("O modelo respondeu com conteúdo vazio.")

    return response.choices[0].message.content.strip()
