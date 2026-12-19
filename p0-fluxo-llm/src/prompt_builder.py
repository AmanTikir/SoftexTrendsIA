from src.exceptions import ErroEntradaUsuario

def validar_produto(produto: str) -> str:
    """Valida e limpa o nome do produto informado pelo consumidor."""
    if not produto or not produto.strip():
        raise ErroEntradaUsuario("Nenhum produto foi informado. Digite o nome de um item para análise.")
    
    produto_limpo = produto.strip()
    if len(produto_limpo) < 2:
        raise ErroEntradaUsuario("O nome do produto é muito curto para gerar um guia de compra.")
        
    return produto_limpo

def construir_mensagens(produto: str) -> list[dict]:
    """Monta a estrutura de mensagens (system + user) para o guia de Black Friday."""
    produto_validado = validar_produto(produto)

    prompt_sistema = (
        "Você é um assistente de compras paciente e didático, especializado em ajudar "
        "consumidores leigos ou idosos a avaliarem ofertas de Black Friday sem jargões técnicos.\n"
        "Para o produto informado, gere um guia prático de decisão de compra contendo exatamente:\n"
        "1. O que observar antes de comprar (explicado em linguagem simples);\n"
        "2. Principais tipos ou categorias do produto;\n"
        "3. Fabricantes/marcas geralmente confiáveis;\n"
        "4. Faixa de preço esperada em condições normais (para identificar descontos reais);\n"
        "5. Alerta de pegadinhas comuns na Black Friday.\n"
        "Se o termo informado não corresponder a um produto real identificável, informe isso "
        "educadamente e peça mais detalhes, sem inventar preços."
    )

    return [
        {"role": "system", "content": prompt_sistema},
        {"role": "user", "content": f"Produto que desejo avaliar para compra: {produto_validado}"},
    ]
