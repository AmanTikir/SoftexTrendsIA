import requests

def consultar_llm(mensagens: list[dict], config: dict) -> str:
    headers = {
        "Authorization": f"Bearer {config['api_key']}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": config["model"],
        "messages": mensagens,
        "temperature": 0.4,  # Baixa criatividade para evitar alucinação em preços/marcas
    }

    resposta = requests.post(config["api_url"], json=payload, headers=headers)
    resposta.raise_for_status()
    dados = resposta.json()
    return dados["choices"][0]["message"]["content"]