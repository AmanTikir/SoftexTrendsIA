import openai

def consultar_llm(mensagens: list[dict], config: dict) -> str:
    client = openai.OpenAI(
        base_url=config["base_url"],
        api_key=config["api_key"],
        http_client=openai.DefaultHttpxClient(verify=False),
        timeout=300,
    )

    response = client.chat.completions.create(
        model=config["model"],
        messages=mensagens,
        temperature=0.4,
    )
    return response.choices[0].message.content
